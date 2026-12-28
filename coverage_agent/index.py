"""Local search index of policy titles and codes.

Why it exists: the CMS Coverage API can list every policy but has no keyword search.
Build it with:  uv run python -m coverage_agent.index
"""

import re
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .cms import CmsClient
from .config import DATA_DIR, license_accepted
from .dates import parse_date

LISTS = {  # kind of policy -> CMS list endpoint
    "NCD": "reports/national-coverage-ncd",
    "LCD": "reports/local-coverage-final-lcds",
    "Article": "reports/local-coverage-articles",
}
WORKERS = 10  # parallel requests: quick enough, still gentle on a public API
SCHEMA = """
CREATE TABLE policies (
    id TEXT PRIMARY KEY, kind TEXT, number INTEGER, version INTEGER, title TEXT,
    contractors TEXT, effective TEXT, retired TEXT);
CREATE TABLE states (policy_id TEXT, state TEXT, PRIMARY KEY (policy_id, state));
CREATE TABLE codes (policy_id TEXT, code TEXT, description TEXT, PRIMARY KEY (policy_id, code));
CREATE VIRTUAL TABLE words USING fts5(policy_id UNINDEXED, body, tokenize = 'porter unicode61');
"""


class PolicyIndex:
    def __init__(self, path: Path | str):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row

    def create(self):
        self.db.executescript(SCHEMA)

    def add(self, *, id, kind, number, version, title, contractors="", effective=None, retired=None):
        self.db.execute("INSERT INTO policies VALUES (?,?,?,?,?,?,?,?)",
                        (id, kind, number, version, title, contractors, effective, retired))
        self.db.execute("INSERT INTO words VALUES (?,?)", (id, title))

    def add_states(self, policy_id: str, states: list[str]):
        self.db.executemany("INSERT OR IGNORE INTO states VALUES (?,?)", [(policy_id, s) for s in states])

    def add_codes(self, policy_id: str, codes: dict[str, str]):
        """Code descriptions are searchable too. They often use words a title leaves out."""
        self.db.executemany("INSERT OR IGNORE INTO codes VALUES (?,?,?)",
                            [(policy_id, code.upper(), text) for code, text in codes.items()])
        self.db.execute("INSERT INTO words VALUES (?,?)", (policy_id, " ".join(codes.values())))

    def get(self, policy_id: str) -> dict | None:
        row = self.db.execute("SELECT * FROM policies WHERE id = ?", (policy_id.strip().upper(),)).fetchone()
        row = row or self.db.execute("SELECT * FROM policies WHERE id = ? COLLATE NOCASE", (policy_id.strip(),)).fetchone()
        return dict(row) if row else None

    def by_number(self, kind: str, number: int) -> dict | None:
        row = self.db.execute("SELECT * FROM policies WHERE kind = ? AND number = ?", (kind, number)).fetchone()
        return dict(row) if row else None

    def has_codes(self) -> bool:
        return self.db.execute("SELECT 1 FROM codes LIMIT 1").fetchone() is not None

    def search(self, words: str | None, code: str | None, state: str | None, limit: int = 15) -> list[dict]:
        """Rank by code match first, then by how well the words match. One result per title."""
        scores: dict[str, float] = {}
        if words:
            # Quote each word so punctuation can't be read as search syntax. OR keeps recall high.
            terms = " OR ".join(f'"{w}"' for w in re.findall(r"\w+", words))
            if terms:
                for row in self.db.execute(
                        "SELECT policy_id, bm25(words) AS score FROM words WHERE words MATCH ?", (terms,)):
                    scores[row["policy_id"]] = min(scores.get(row["policy_id"], 0), row["score"])
        if code:
            for row in self.db.execute("SELECT policy_id FROM codes WHERE code = ?", (code.strip().upper(),)):
                scores[row["policy_id"]] = scores.get(row["policy_id"], 0) - 1000
        # Regional contractors often publish their own copy of one policy under the same title.
        # Group the copies, or a single title can fill the page and hide everything else.
        groups: dict[tuple, dict] = {}
        for policy_id in sorted(scores, key=lambda p: (scores[p], p)):
            policy = self.get(policy_id)
            policy["states"] = [r["state"] for r in self.db.execute(
                "SELECT state FROM states WHERE policy_id = ? ORDER BY state", (policy_id,))]
            if state and policy["states"] and state.casefold() not in map(str.casefold, policy["states"]):
                continue
            group = groups.setdefault((policy["kind"], policy["title"].casefold()), {
                "kind": policy["kind"], "title": policy["title"], "code_match": False, "policies": []})
            group["code_match"] |= scores[policy_id] <= -1000
            group["policies"].append(policy)
        return list(groups.values())[:limit]


CODE_LISTS = {"LCD": ("data/lcd/hcpc-code", "lcdid"), "Article": ("data/article/hcpc-code", "articleid")}


def _add_all_codes(client: CmsClient, index: PolicyIndex):
    """One request per local document. Cached, so only new versions are fetched on a rebuild."""
    documents = index.db.execute("SELECT id, kind, number, version FROM policies WHERE kind != 'NCD'").fetchall()

    def fetch(document):
        path, id_name = CODE_LISTS[document["kind"]]
        return client.get(path, **{id_name: document["number"], "ver": document["version"]})

    with ThreadPoolExecutor(WORKERS) as pool:
        for document, rows in zip(documents, pool.map(fetch, documents)):
            codes = {r["hcpc_code_id"].strip(): r.get("long_description") or r.get("short_description") or "" for r in rows}
            if codes:
                index.add_codes(document["id"], codes)


def build(client: CmsClient, path: Path, refresh: bool = False) -> PolicyIndex:
    """Build beside the old index and swap it in, so a failed build never leaves half an index."""
    temporary = path.with_suffix(".building")
    temporary.unlink(missing_ok=True)
    index = PolicyIndex(temporary)
    index.create()
    for kind, endpoint in LISTS.items():
        # CMS can list a future version beside the current one. Keep the newest here;
        # PolicyLibrary walks back to the version in effect on the order date.
        newest = {}
        for row in sorted(client.get(endpoint, refresh=refresh), key=lambda r: int(r["document_version"])):
            newest[row["document_display_id"]] = row
        for row in newest.values():
            effective, retired = parse_date(row.get("effective_date")), parse_date(row.get("retirement_date"))
            index.add(id=row["document_display_id"], kind=kind, number=int(row["document_id"]),
                      version=int(row["document_version"]), title=row["title"].strip(),
                      contractors=" / ".join(re.split(r"(?:\r\n){2,}", row.get("contractor_name_type", ""))).replace("\r\n", " "),
                      effective=effective and effective.isoformat(), retired=retired and retired.isoformat())
    # Local policies apply only where their contractor works, so record the states for each.
    states = client.get("metadata/states", refresh=refresh)
    with ThreadPoolExecutor(WORKERS) as pool:
        lists = pool.map(lambda s: client.get(LISTS["LCD"], refresh=refresh, state_id=s["state_id"]), states)
        for state, rows in zip(states, lists):
            for row in rows:
                index.add_states(row["document_display_id"], [state["description"]])
    if client.license_accepted:
        _add_all_codes(client, index)
    index.db.commit()
    index.db.close()
    temporary.replace(path)
    return PolicyIndex(path)


if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)
    built = build(CmsClient(DATA_DIR / "cms", license_accepted()), DATA_DIR / "policies.db")
    for name in ("policies", "states", "codes"):
        print(name, built.db.execute(f"SELECT count(*) FROM {name}").fetchone()[0])
