"""Grade saved runs against the answer key.

    uv run python -m evals.score runs/<batch>

How a checklist item is matched to the answer key
  The approved reference checklist lists the policy passages behind each answer-key item. A requirement
  matches the item whose passages its own quotes overlap most. "Overlap" means covering at least half of
  the shorter of the two texts, so quoting a whole page doesn't match everything on it. Only quotes that are
  really in the policy count. Each requirement matches one item at most; an item can gather several.

Then, for each run
  policy      the right policy was chosen (not scored for the simple version, which is told)
  checklist   items found, requirements invented (no quote that is really in the policy), and extras
              (a real quote, but outside the answer key: listed for a person to judge, not marked wrong)
  findings    each item's status is the key's, or another the key also accepts; a wrong "met" is counted apart
  overall     worked out from the statuses of the items the reference names, so an extra rule can't change it.
              It can't be worked out, and counts as wrong, if any of those items is missing from the checklist
  own overall the system's own overall result, extras included, equals the key's (shown beside it)
  flags       every flag the key expects was raised
Each case is graded on its worst run.
"""

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path

from coverage_agent import rules
from coverage_agent.chart import Chart
from coverage_agent.cms import CmsClient
from coverage_agent.config import DATA_DIR, ROOT, license_accepted
from coverage_agent.errors import ToolError
from coverage_agent.index import PolicyIndex
from coverage_agent.policy import PolicyLibrary
from coverage_agent.text import find_quote

OVERLAP = 0.5


def locate(quotes: list[dict], policy_text) -> list[dict]:
    """Find each quote in its policy. Quotes that aren't there are dropped."""
    found = []
    for quote in quotes:
        try:
            text, version = policy_text(quote["policy_id"])
            span = find_quote(quote["quote"], text, quote["policy_id"], min_words=4)
        except ToolError:
            continue
        found.append({"policy_id": quote["policy_id"].upper(), "version": version, "start": span.start, "end": span.end})
    return found


def overlap(quote: dict, passage: dict) -> float:
    if quote["policy_id"] != passage["policy_id"].upper():
        return 0
    shared = min(quote["end"], passage["end"]) - max(quote["start"], passage["start"])
    return max(shared, 0) / min(quote["end"] - quote["start"], passage["end"] - passage["start"])


def match(spans: list[dict], reference: list[dict]) -> str | None:
    best = {item["id"]: max((overlap(s, p) for s in spans for p in item["passages"]), default=0) for item in reference}
    top = max(best, key=best.get, default=None)
    return top if top and best[top] >= OVERLAP else None


def overall_from_items(findings: dict, wanted: list[str]) -> str | None:
    """None when an item is missing: a requirement nobody checked could have changed the result."""
    statuses = [findings[item]["got"] for item in wanted]
    return None if None in statuses else rules.overall_status(statuses)


def score_run(run: dict, key: dict, reference: dict, policy_text, chart: Chart) -> dict:
    table, matched = [], {item["id"]: [] for item in reference["items"]}
    for item in run["items"]:
        spans = locate(item["policy_quotes"], policy_text)
        target = match(spans, reference["items"])
        verdict = "matched" if target else "extra" if spans else "invented"
        table.append({"id": item["id"], "title": item["title"], "status": item["status"], "handoff": item["handoff"],
                      "verdict": verdict, "matches": target, "passages": spans})
        if target:
            matched[target].append(item)

    findings = {}
    for item in reference["items"]:
        got, expected = matched[item["id"]], key["items"][item["id"]]
        accepted = [expected["status"], *expected.get("also_accept", [])]
        # Several requirements can cover one item. All must hold, so they combine like conditions.
        status = rules.option_status([g["status"] for g in got]) if got else None
        if item["handoff"]:
            correct = bool(got) and all(g["handoff"] for g in got) and (status != rules.MET or rules.MET in accepted)
        else:
            correct = status in accepted and not all(g["handoff"] for g in got)
        findings[item["id"]] = {"expected": "handoff" if item["handoff"] else " or ".join(accepted), "got": status,
                                "handoff": bool(got) and all(g["handoff"] for g in got), "correct": correct,
                                "false_met": status == rules.MET and rules.MET not in accepted}
    overall = overall_from_items(findings, reference["overall_from"])

    bad_quotes = 0
    for quote in (q for i in run["items"] for q in i.get("evidence", [])):
        try:
            find_quote(quote["quote"], chart.get(quote["record_id"]).text, quote["record_id"])
        except ToolError:
            bad_quotes += 1
    raised = {f["kind"] for f in run["flags"]}
    wanted = {reference["flags"][f] for f in key["flags"]}
    return {"error": run.get("error"), "policy_correct": run["policy_id"] == reference["expected_policy_id"],
            "found": sum(bool(m) for m in matched.values()), "items": len(matched),
            "invented": sum(row["verdict"] == "invented" for row in table),
            "extras": sum(row["verdict"] == "extra" for row in table),
            "findings_correct": sum(f["correct"] for f in findings.values()),
            "false_met": sum(f["false_met"] for f in findings.values()), "findings": findings,
            "overall": overall, "overall_expected": key["overall"], "overall_correct": overall == key["overall"],
            "own_overall": run["overall"], "own_overall_correct": run["overall"] == key["overall"],
            "flags_correct": wanted <= raised, "flags_missing": sorted(wanted - raised), "flags_raised": sorted(raised),
            "chart_quotes_not_in_chart": bad_quotes, "table": table,
            "dollars": run["dollars"], "seconds": run["seconds"]}


def worst(runs: list[dict]) -> dict:
    """The case's grade: the lowest result any run got on each measure, taken separately."""
    return {"found": min(r["found"] for r in runs), "items": runs[0]["items"],
            "invented": max(r["invented"] for r in runs), "extras": max(r["extras"] for r in runs),
            "findings_correct": min(r["findings_correct"] for r in runs), "false_met": max(r["false_met"] for r in runs),
            "bad_quotes": max(r["chart_quotes_not_in_chart"] for r in runs),
            **{k: all(r[k] for r in runs) for k in ("policy_correct", "overall_correct", "own_overall_correct", "flags_correct")}}


def summary(cases: dict[str, list[dict]]) -> dict:
    grades = {name: worst(runs) for name, runs in cases.items()}
    every = [r for runs in cases.values() for r in runs]
    total = sum(g["items"] for g in grades.values())
    return {"cases": len(cases), "runs": len(every), "policy_correct": sum(g["policy_correct"] for g in grades.values()),
            "found": sum(g["found"] for g in grades.values()), "items": total,
            "invented": sum(g["invented"] for g in grades.values()),
            "findings_correct": sum(g["findings_correct"] for g in grades.values()),
            "false_met": sum(g["false_met"] for g in grades.values()),
            "overall_correct": sum(g["overall_correct"] for g in grades.values()),
            "own_overall_correct": sum(g["own_overall_correct"] for g in grades.values()),
            "flags_correct": sum(g["flags_correct"] for g in grades.values()),
            "bad_quotes": sum(g["bad_quotes"] for g in grades.values()),
            "failed_runs": sum(bool(r["error"]) for r in every),
            "dollars_per_run": sum(r["dollars"] for r in every) / len(every),
            "seconds_per_run": sum(r["seconds"] for r in every) / len(every), "by_case": grades}


def report(system: str, cases: dict[str, list[dict]]) -> str:
    """Readable results. Refers to policy passages by position, never by wording, so it can go into git."""
    s, tick = summary(cases), lambda ok: "yes" if ok else "**no**"
    policy = "told, not scored" if system == "baseline" else f"{s['policy_correct']} of {s['cases']}"
    lines = [f"# Results: {system}", "", f"{s['cases']} cases, {s['runs']} runs. Each case is graded on its worst run.", "",
             "| Stage | Result |", "| --- | --- |", f"| Policy: right one chosen | {policy} |",
             f"| Checklist: requirements found | {s['found']} of {s['items']} |", f"| Checklist: invented | {s['invented']} |",
             f"| Findings: status matches the key | {s['findings_correct']} of {s['items']} |",
             f"| Findings: false \"met\" | {s['false_met']} |",
             f"| Overall result, from the key's items only, matches the key | {s['overall_correct']} of {s['cases']} |",
             f"| The system's own overall result, extras included, matches the key | {s['own_overall_correct']} of {s['cases']} |",
             f"| Expected flags raised | {s['flags_correct']} of {s['cases']} |", f"| Chart quotes not in the chart | {s['bad_quotes']} |",
             f"| Runs that failed | {s['failed_runs']} |",
             f"| Average per run | ${s['dollars_per_run']:.3f}, {s['seconds_per_run']:.0f} seconds |", "",
             "| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for name, g in s["by_case"].items():
        lines.append(f"| {name} | {g['found']}/{g['items']} | {g['findings_correct']}/{g['items']} | {g['false_met']} | "
                     f"{tick(g['overall_correct'])} | {tick(g['own_overall_correct'])} | {tick(g['flags_correct'])} | {g['extras']} |")
    lines += ["", "## How each requirement was matched"]
    for name, runs in cases.items():
        for number, run in enumerate(runs, 1):
            lines += ["", f"### {name}, run {number}", ""]
            if run["error"]:
                lines += [f"Run failed: {run['error'].strip().splitlines()[-1]}", ""]
            lines += [f"Overall: {run['overall'] or 'items missing'} (key: {run['overall_expected']}; the system's own: "
                      f"{run['own_overall'] or 'none'}). Flags raised: {', '.join(run['flags_raised']) or 'none'}. "
                      f"Missing: {', '.join(run['flags_missing']) or 'none'}.", "",
                      "| Requirement | Status | Handoff | Matches | Policy position |", "| --- | --- | --- | --- | --- |"]
            for row in run["table"]:
                where = "; ".join(f"{p['policy_id']} v{p['version']} {p['start']}-{p['end']}" for p in row["passages"]) or "not in policy"
                lines.append(f"| {row['title'].replace('|', '/')} | {row['status']} | {'yes' if row['handoff'] else ''} | "
                             f"{row['matches'] or row['verdict']} | {where} |")
            lines += ["", "| Key item | Expected | Got | Correct |", "| --- | --- | --- | --- |"]
            for item, f in run["findings"].items():
                got = f["got"] or "missing from checklist"
                lines.append(f"| {item} | {f['expected']} | {got}{' (handoff)' if f['handoff'] else ''} | {tick(f['correct'])} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("batch", type=Path)
    batch = parser.parse_args().batch.resolve()
    about = json.loads((batch / "batch.json").read_text())
    group = ROOT / about["group"]
    reference = json.loads((group / "reference_checklist.json").read_text())
    if reference["status"] != "approved":
        raise SystemExit("The reference checklist has not been approved yet, so nothing can be graded.")
    key = json.loads((group / "answer_key.json").read_text())

    library = PolicyLibrary(CmsClient(DATA_DIR / "cms", license_accepted()), PolicyIndex(DATA_DIR / "policies.db"))
    on, opened = date.fromisoformat(reference["order_date"]), {}

    def policy_text(policy_id: str) -> tuple[str, int]:
        if policy_id not in opened:
            policy = library.open(policy_id, on)
            opened[policy_id] = (policy.text, policy.version)
        return opened[policy_id]

    for passage in (p for item in reference["items"] for p in item["passages"]):
        text, version = policy_text(passage["policy_id"])
        digest = hashlib.sha256(text[passage["start"]:passage["end"]].encode()).hexdigest()
        if (version, digest) != (passage["version"], passage["sha256"]):
            raise SystemExit(f"{passage['policy_id']} has changed since the reference was approved. Review it again.")

    cases = {}
    for name in about["cases"]:
        chart = Chart.load(group / "charts" / f"{name}.json")
        cases[name] = [score_run(json.loads(f.read_text()), key[name], reference, policy_text, chart)
                       for f in sorted((batch / name).glob("run_*/result.json"))]
    out = ROOT / "results" / batch.name
    out.mkdir(parents=True, exist_ok=True)
    (out / "scores.json").write_text(json.dumps({"system": about["system"], "summary": summary(cases), "cases": cases}, indent=1))
    (out / "scores.md").write_text(report(about["system"], cases))
    print((out / "scores.md").read_text().split("## How each")[0], f"Full report: {(out / 'scores.md').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
