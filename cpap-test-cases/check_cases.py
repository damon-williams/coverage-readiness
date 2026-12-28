"""Check the charts against the answer key by re-deriving each result from the chart text.

Also re-derives the other statuses the key accepts and its optional flags. DECISIONS.md explains them.
"""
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
    also, optional = {}, []
    other_member = re.search(r"Member ID: (\S+)", s).group(1) != member
    if other_member and a == "met":
        also["A"] = ["needs_human_review"]  # the test date comes from a report that may not be this patient's
    if 14 < ahi < 15:
        optional.append("unclear_policy")
    if summary != ahi:
        optional.append("conflicting_evidence")
    if other_member or optional:
        b = "needs_human_review"
    elif ahi >= 15:
        b = "met" if events >= 30 else "not_met"
        if hours < 2 and 10 <= events < 30:  # the short-test rule can also be read as letting symptoms lower the minimum
            also["B"] = ["met" if support else "not_found"]
    elif ahi >= 5:
        b = "not_met" if events < 10 else ("met" if support else "not_found")
    else:
        b = "not_met"
    d = "met" if "Signature:" in docs["order"] and "Sent to supplier:" in docs["order"] else "not_found"
    return docs, {"A": a, "B": b, "D": d}, also, optional


def overall_status(items):
    return ("needs_human_review" if "needs_human_review" in items.values() else
            "documentation_looks_complete" if set(items.values()) == {"met"} else "gaps_found")


paths = sorted((ROOT / "charts").glob("*.json"))
assert [p.stem for p in paths] == sorted(KEY), "charts and answer key do not line up"
for path in paths:
    k = KEY[path.stem]
    docs, items, also, optional = derive(json.loads(path.read_text()))
    overall = overall_status(items)
    assert overall == k["overall"], (path.stem, overall)
    for i, status in items.items():
        assert status == k["items"][i]["status"], (path.stem, i, status)
        assert also.get(i, []) == k["items"][i].get("also_accept", []), (path.stem, i, also)
        for other in also.get(i, []):
            assert overall_status({**items, i: other}) == overall, (path.stem, i, other, "changes the overall result")
    assert optional == k.get("optional_flags", []), (path.stem, optional)
    quotes = [e for v in k["items"].values() for e in v["evidence"]]
    for e in quotes:
        assert e["quote"] in docs[e["source"]], (path.stem, e)
    print(f"{path.stem}: {overall}, {len(quotes)} quotes found")
print(f"All {len(paths)} cases pass")
