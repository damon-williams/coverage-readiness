"""Open a policy in the version that was in effect on a given date, split into readable sections."""

from dataclasses import dataclass, field
from datetime import date

from .cms import CmsClient
from .dates import parse_date
from .errors import NeedsLicense, ToolError
from .index import PolicyIndex
from .text import html_to_text

PART_SIZE = 6000  # characters; small enough to read one topic at a time, about 1,500 tokens

# Where each kind of document lives, and what CMS calls its date fields.
ENDPOINTS = {
    "NCD": ("data/ncd", "ncdid", "ncdver", "effective_date", "effective_end_date"),
    "LCD": ("data/lcd", "lcdid", "ver", "rev_eff_date", "rev_end_date"),
    "Article": ("data/article", "articleid", "ver", "article_eff_date", "article_end_date"),
}
# Bookkeeping, not policy content. Every other text field becomes a section, so a field
# we didn't anticipate is shown to the agent instead of being silently dropped.
SKIP = {"title", "status", "last_updated", "revision_history", "history_exp", "synopsis_changes",
        "ama_statement", "transmittal_url", "keywords", "issue", "issue_change", "source_info", "bibliography"}


@dataclass(frozen=True)
class Policy:
    id: str
    kind: str
    version: int
    title: str
    effective: date | None
    ends: date | None
    sections: dict[str, str]
    related: list[dict] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def text(self) -> str:
        return "\n".join(self.sections.values())


def split_sections(row: dict) -> dict[str, str]:
    """One section per field; long fields become numbered parts, cut only between paragraphs."""
    sections = {}
    for name, raw in row.items():
        if name in SKIP or not isinstance(raw, str):
            continue
        text = html_to_text(raw)
        if len(text) < 40:  # dates, ids and N/A
            continue
        parts, current = [], ""
        for paragraph in text.split("\n"):
            if current and len(current) + len(paragraph) > PART_SIZE:
                parts.append(current)
                current = ""
            current = f"{current}\n{paragraph}" if current else paragraph
        parts.append(current)
        for number, part in enumerate(parts, 1):
            sections[f"{name}.{number}" if len(parts) > 1 else name] = part
    return sections


class PolicyLibrary:
    def __init__(self, client: CmsClient, index: PolicyIndex):
        self.client, self.index = client, index

    def open(self, policy_id: str, on: date) -> Policy:
        entry = self.index.get(policy_id)
        if not entry:
            raise ToolError(f"No policy has the id {policy_id!r}. Use an id returned by search_policies.")
        if entry["retired"] and on >= date.fromisoformat(entry["retired"]):
            raise ToolError(f"{entry['id']} was retired on {entry['retired']}, before the order date {on}.")
        path, id_name, version_name, starts, ends = ENDPOINTS[entry["kind"]]
        chosen = None
        # Versions count up, so walk back from the newest until one had already started.
        for version in range(entry["version"], 0, -1):
            rows = self.client.get(path, **{id_name: entry["number"], version_name: version})
            if not rows:
                continue
            effective = self._start_date(rows[0], starts)
            # CMS never posted a date for some long-standing national policies. They are still
            # listed as current, so open them and say the date is unknown.
            if not effective and entry["kind"] != "NCD":
                continue
            if effective and effective > on:
                continue
            if chosen and effective != chosen[2]:
                break  # an earlier policy, not an earlier edit of the same one
            # CMS sometimes edits a document without changing its effective date. Keep walking to
            # the wording that was published by the order date, which is what the clinic could see.
            edited = parse_date(rows[0].get("last_updated"))
            published = not edited or edited <= on
            if published or not chosen:
                chosen = (version, rows[0], effective, published)
            if published:
                break
        if not chosen:
            raise ToolError(f"No version of {entry['id']} was in effect on {on}.")
        return self._policy(entry, *chosen, parse_date(chosen[1].get(ends)), on)

    @staticmethod
    def _start_date(row: dict, starts: str) -> date | None:
        """Some documents leave the usual date blank.

        A local policy that was never revised has only its original effective date, and a
        background article can have only the date it was published.
        """
        return next((day for name in (starts, "orig_det_eff_date", "article_pub_date")
                     if (day := parse_date(row.get(name)))), None)

    def _policy(self, entry, version, row, effective, published, ended, on) -> Policy:
        notes = []
        if not effective:
            posted = html_to_text(row.get(ENDPOINTS[entry["kind"]][3]) or "") or "blank"
            notes.append(f"The effective date of this version is unknown, so code could not confirm it was in effect on "
                         f"{on}. CMS's entry for the date: {posted}")
        if ended and ended < on:
            notes.append(f"This version ended on {ended}, before the order date. Check that it still applies.")
        if version != entry["version"]:
            notes.append(f"A newer version ({entry['version']}) exists but was not in effect or not yet published on {on}.")
        if not published:
            notes.append(f"CMS edited this version after {on}. The wording at that date is not available.")
        related = self._related(entry, version, notes)
        return Policy(entry["id"], entry["kind"], version, entry["title"], effective, ended,
                      split_sections(row), related, notes)

    def _related(self, entry, version, notes) -> list[dict]:
        if entry["kind"] == "NCD":
            return []  # the API links local documents to national ones, not the reverse
        path, id_name, version_name, *_ = ENDPOINTS[entry["kind"]]
        params = {id_name: entry["number"], version_name: version}
        links = []
        try:
            for row in self.client.get(f"{path}/related-documents", **params):
                links += [("Article", row.get("r_article_id")), ("LCD", row.get("r_lcd_id"))]
            for row in self.client.get(f"{path}/related-ncd-documents", **params):
                links.append(("NCD", row.get("r_ncd_id")))
        except NeedsLicense:
            raise
        except ToolError as error:
            notes.append(f"Related documents could not be listed: {error}")
        found = [self.index.by_number(kind, int(number)) for kind, number in links if number]
        unique = {p["id"]: {"policy_id": p["id"], "title": p["title"]} for p in found if p and p["id"] != entry["id"]}
        return list(unique.values())
