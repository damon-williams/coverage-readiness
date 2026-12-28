"""Re-derive the deciding facts in each new test-case folder from the chart text, and compare them with the key.

Run: python3 glucose-monitor-test-cases/shared/check_cases.py. build_cases.py already checks quotes, patient details and the overall result.
This is a second look, written by the same author. It isn't a substitute for review by someone else.
"""
import json
import re
from datetime import date
from pathlib import Path

from case_tools import texts

ROOT = Path(__file__).resolve().parents[2]


def day(text):
    return date.fromisoformat(text)


def months_before(d, n):
    y, m = divmod(d.year * 12 + d.month - 1 - n, 12)
    return date(y, m + 1, d.day)


def glucose(docs, ordered, born):
    dated = r"(?:Visit date|Seen|Date|Date of service|Visit|Encounter date): (\d{4}-\d\d-\d\d)"
    visits = [day(re.search(dated, t).group(1)) for t in docs.values() if re.search(r"VISIT|FOLLOW-UP", t.splitlines()[0])]
    c = "met" if any(months_before(ordered, 6) <= v <= ordered for v in visits) else "not_met"
    text = "\n".join(docs.values())
    using = bool(re.search(r"injects insulin|insulin glargine \d+ units nightly|Basal insulin", text))
    stopped = "stopped it in September" in text
    lows = {(d, int(v)) for d, v in re.findall(r"(2026-\d\d-\d\d)  .*?  +(\d\d) mg/dL", text) if int(v) < 54}
    lows |= {(d, int(v)) for v, d in re.findall(r"one reading of (\d\d) mg/dL on (2026-\d\d-\d\d)", text) if int(v) < 54}
    changes = re.findall(r"^\s+(2026-\d\d-\d\d)  (?:evening )?glipizide", text, re.M)
    if using:
        b = "needs_human_review" if stopped else "met"
    elif len(lows) > 1:
        b = "met" if sum(c < max(lows)[0] for c in changes) > 1 else "not_found"
    else:
        b = "not_met" if lows else "not_found"
    return {"B": b, "C": c}


def oxygen(docs, ordered, born):
    text = "\n".join(docs.values())
    report = next(t for i, t in docs.items() if i in {"oximetry-report", "lab-oximetry", "walk-test", "oxygen-check", "blood-gas", "oximetry-results"})
    c = "not_met" if "equipment supplier)" in report else "met"
    if m := re.search(r"PO2 (\d\d) mm Hg   O2", report):
        return {"B": "met" if int(m.group(1)) <= 55 else "not_met", "C": c}
    rest = int(re.search(r"(?:SpO2: |room air: |steady for 5 minutes\): |resting, room air \.+ |Rest, awake, room air \.+ )(\d\d)%", report).group(1))
    noted = re.search(r"(\d\d)% on room air at rest", text)
    walk = re.search(r"[Ww]alking, room air(?:, lowest)? \.+ (\d\d)%", report)
    if noted and int(noted.group(1)) != rest:
        b = "needs_human_review"
    elif rest <= 88 or (rest == 89 and "moderate pulmonary hypertension" in text):
        b = "met"
    elif walk and int(walk.group(1)) <= 88:
        b = "met" if re.search(r"with oxygen \.+ \d\d%", report) else "not_found"
    else:
        b = "not_met"
    return {"B": b, "C": c}


def scan(docs, ordered, born):
    text = "\n".join(docs.values())
    age = ordered.year - born.year - ((ordered.month, ordered.day) < (born.month, born.day))
    assert f"{age}-year-old" in text, "age in the note doesn't match the birth date"
    packs = int(re.search(r"(\d+) pack-years", text).group(1))
    if m := re.search(r"about (\d+), never", text):
        years = int(re.search(r"how many years\?  (\d+)", text).group(1))
        c = "met" if int(m.group(1)) / 20 * years == packs else "needs_human_review"
    else:
        c = "met" if packs >= 20 else "not_met"
    quit = re.search(r"(?:Quit for good in|Stopped) (?:March|June) (\d{4})", text)
    return {"A": "met" if 50 <= age <= 77 else "not_met", "C": c,
            "D": "met" if not quit or ordered.year - int(quit.group(1)) < 15 else "not_met",
            "F": "met" if "decision aid" in text else "not_found"}


for folder, derive in {"glucose-monitor-test-cases": glucose, "oxygen-test-cases": oxygen, "procedure-test-cases": scan}.items():
    group = ROOT / folder
    keys, ref = (json.loads((group / f).read_text()) for f in ("answer_key.json", "reference_checklist.json"))
    paths = sorted((group / "charts").glob("*.json"))
    assert [p.stem for p in paths] == sorted(keys), (folder, "charts and key don't line up")
    for path in paths:
        chart, k = json.loads(path.read_text()), keys[path.stem]
        res = [e["resource"] for e in chart["entry"]]
        ordered = next(r["authoredOn"] for r in res if r["resourceType"].endswith("Request"))
        assert ordered == ref["order_date"], (folder, path.stem, "order date differs from the reference")
        assert set(k["items"]) == {i["id"] for i in ref["items"]}, (folder, path.stem, "items differ from the reference")
        docs = {i: t for i, t in texts(chart).items() if "\n" in t}
        got = derive(docs, day(ordered), day(res[0]["birthDate"]))
        assert got == {i: k["items"][i]["status"] for i in got}, (folder, path.stem, got)
    print(f"{folder}: {len(paths)} cases match the key")
