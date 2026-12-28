"""Check the charts against the answer key by re-deriving each result from the chart text."""
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
if (ROOT / "cpap-test-cases").exists():
    ROOT = ROOT / "cpap-test-cases"
KEY = json.loads((ROOT / "answer_key.json").read_text())
SYMPTOMS = ["excessive daytime sleepiness", "impaired cognition", "mood disorder", "insomnia"]
CONDITIONS = ["hypertension", "ischemic heart disease", "stroke"]


def num(pattern, text):
    return float(re.search(pattern, text).group(1))


def derive(bundle):
    res = [e["resource"] for e in bundle["entry"]]
    docs = {r["id"]: base64.b64decode(r["content"][0]["attachment"]["data"]).decode()
            for r in res if r["resourceType"] == "DocumentReference"}
    docs.update({r["id"]: r["code"]["text"] for r in res if r["resourceType"] == "Condition"})
    member = next(r for r in res if r["resourceType"] == "Patient")["identifier"][0]["value"]
    s, visit = docs["sleep-report"], docs.get("visit-note")
    study = re.search(r"Date of study: (\S+)", s).group(1)
    a = "not_found" if not visit else (
        "met" if re.search(r"Date of visit: (\S+)", visit).group(1) < study else "not_met")
    ahi, events = num(r"AHI \(events per hour\): ([\d.]+)", s), num(r"Total events: (\d+)", s)
    hours, summary = num(r"Recording time \(hours\): ([\d.]+)", s), num(r"AHI ([\d.]+) events", s)
    assert abs(round(events / hours, 1) - ahi) < 1e-9, "AHI does not equal events / hours"
    assert num(r"Apneas: (\d+)", s) + num(r"Hypopneas: (\d+)", s) == events
    text = " ".join(docs.values()).lower()
    support = any(t in text for t in SYMPTOMS + CONDITIONS)
    if re.search(r"Member ID: (\S+)", s).group(1) != member or summary != ahi or 14 < ahi < 15:
        b = "needs_human_review"
    elif ahi >= 15:
        b = "met" if events >= 30 or (hours < 2 and support and events >= 10) else "not_met"
    elif ahi >= 5:
        b = "not_met" if events < 10 else ("met" if support else "not_found")
    else:
        b = "not_met"
    d = "met" if "Signature:" in docs["order"] and "Sent to supplier:" in docs["order"] else "not_found"
    items = {"A": a, "B": b, "D": d}
    overall = ("needs_human_review" if "needs_human_review" in items.values() else
               "documentation_looks_complete" if set(items.values()) == {"met"} else "gaps_found")
    return docs, items, overall


paths = sorted((ROOT / "charts").glob("*.json"))
assert [p.stem for p in paths] == sorted(KEY), "charts and answer key do not line up"
for path in paths:
    k = KEY[path.stem]
    docs, items, overall = derive(json.loads(path.read_text()))
    assert overall == k["overall"], (path.stem, overall)
    for i, status in items.items():
        assert status == k["items"][i]["status"], (path.stem, i, status)
    quotes = [e for v in k["items"].values() for e in v["evidence"]]
    for e in quotes:
        assert e["quote"] in docs[e["source"]], (path.stem, e)
    print(f"{path.stem}: {overall}, {len(quotes)} quotes found")
print(f"All {len(paths)} cases pass")
