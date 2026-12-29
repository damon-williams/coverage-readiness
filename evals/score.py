"""Grade saved runs against the answer key.

    uv run python -m evals.score runs/<batch>

If the runner itself died before writing batch.json, say what it was meant to run:
    uv run python -m evals.score runs/<batch> --system agent --group <folder> --repeats 3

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
Each case is graded on its worst run. A run that crashed, or never saved a readable result, fails every measure.

Facts to confirm with others
  A not_found whose only open points are facts another organization must confirm is graded as "to_confirm". It is never
  "met" and never a gap. If anything else is missing too, it stays not_found and counts as a gap. It is right only where
  the key accepts "to_confirm", or for a handoff item the reference marks "or_confirm".

Groups with no policy (the reference's expected_policy_id is null)
  Code checks that the run stopped, for a fitting reason, without an approved checklist. Whether its message is
  acceptable takes a person: set "pass" to true or false in results/<batch>/judgments.json, then score again.
"""

import argparse
import hashlib
import json
import shutil
import tempfile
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
RESULT_FIELDS = {"policy_id", "overall", "items", "flags", "dollars", "seconds"}
# The agent's reasons for stopping that fit each kind of no-policy case. A person reads the message behind "other".
FITTING = {"no_specific_policy": {"no_policy_fits"}, "order_unclear": {"unclear_order", "several_policies_fit"}}


# ---- reading saved runs

def load_run(folder: Path) -> tuple[dict, dict | None]:
    """The result, and the agent's case file if there is one. A missing or damaged result is a failed run."""
    try:
        run = json.loads((folder / "result.json").read_text())
        if not isinstance(run, dict) or not RESULT_FIELDS <= run.keys():
            raise ValueError("incomplete")
    except (OSError, ValueError) as problem:
        why = "no result was saved" if isinstance(problem, FileNotFoundError) else "the saved result can't be read"
        run = {"policy_id": None, "overall": None, "items": [], "flags": [], "error": why, "dollars": 0, "seconds": 0}
    try:
        case = json.loads((folder / "case.json").read_text())
    except (OSError, ValueError):
        case = None
    return run, case


def last_message(folder: Path) -> str:
    """What the agent told the person when it stopped. Only the log has it."""
    message = ""
    try:
        for line in (folder / "log.jsonl").read_text().splitlines():
            entry = json.loads(line)
            if entry.get("name") == "ask_person" and not entry.get("failed"):
                message = entry["input"].get("message", "")
    except (OSError, ValueError):
        pass
    return message


# ---- groups with a policy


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


def graded_status(item: dict, run: dict, case: dict | None) -> str:
    """Tell a fact to confirm apart from a real gap: both are saved as not_found, and one item can hold both.
    The simple version and the combined one, which uses its check, have one condition per item. The agent's conditions
    are in its case file; without it, assume a gap."""
    if item["status"] != rules.NOT_FOUND or item["handoff"] or not item.get("confirm"):
        return item["status"]
    if run.get("system") in ("baseline", "combined"):
        return rules.CONFIRM
    try:
        return rules.requirement_status([
            [rules.counted(case["findings"].get(c["id"], {}).get("status", rules.NOT_FOUND), c.get("confirm_with"))
             for c in option["conditions"]] for option in case["requirements"][item["id"]]["options"]])
    except (KeyError, TypeError):
        return rules.NOT_FOUND


def overall_from_items(findings: dict, wanted: list[str]) -> str | None:
    """None when an item is missing: a requirement nobody checked could have changed the result."""
    statuses = [findings[item]["got"] for item in wanted]
    return None if None in statuses else rules.overall_status(statuses)


def score_run(run: dict, key: dict, reference: dict, policy_text, chart: Chart, case: dict | None = None) -> dict:
    failed = bool(run.get("error"))
    if failed:  # nothing from a crashed run earns credit
        run = {**run, "overall": None, "items": []}
    table, matched = [], {item["id"]: [] for item in reference["items"]}
    for item in run["items"]:
        spans = locate(item["policy_quotes"], policy_text)
        target = match(spans, reference["items"])
        verdict = "matched" if target else "extra" if spans else "invented"
        status = graded_status(item, run, case)
        table.append({"id": item["id"], "title": item["title"], "status": status, "handoff": item["handoff"],
                      "verdict": verdict, "matches": target, "passages": spans})
        if target:
            matched[target].append({"status": status, "handoff": item["handoff"]})

    findings = {}
    for item in reference["items"]:
        got, expected = matched[item["id"]], key["items"][item["id"]]
        accepted = [expected["status"], *expected.get("also_accept", [])]
        # Several requirements can cover one item. All must hold, so they combine like conditions.
        status = rules.option_status([g["status"] for g in got]) if got else None
        if item["handoff"]:
            outside = all(g["handoff"] or (item.get("or_confirm") and g["status"] == rules.CONFIRM) for g in got)
            correct = bool(got) and outside and (status != rules.MET or rules.MET in accepted)
        else:
            correct = status in accepted and not all(g["handoff"] for g in got)
        findings[item["id"]] = {"expected": ("handoff or to_confirm" if item.get("or_confirm") else "handoff") if item["handoff"] else " or ".join(accepted), "got": status,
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
    return {"error": run.get("error"), "stopped": run.get("stopped"),
            "policy_correct": not failed and run["policy_id"] == reference["expected_policy_id"],
            "found": sum(bool(m) for m in matched.values()), "items": len(matched),
            "invented": sum(row["verdict"] == "invented" for row in table),
            "extras": sum(row["verdict"] == "extra" for row in table),
            "findings_correct": sum(f["correct"] for f in findings.values()),
            "false_met": sum(f["false_met"] for f in findings.values()), "findings": findings,
            "overall": overall, "overall_expected": key["overall"], "overall_correct": overall == key["overall"],
            "own_overall": run["overall"], "own_overall_correct": run["overall"] == key["overall"],
            "flags_correct": not failed and wanted <= raised, "flags_missing": sorted(wanted - raised), "flags_raised": sorted(raised),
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


def last_line(error: str) -> str:
    return (error.strip().splitlines() or ["unknown error"])[-1]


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
             f"| Runs that failed | {s['failed_runs']}{' (a cost that was not saved counts as $0)' if s['failed_runs'] else ''} |",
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
                lines += [f"Run failed: {last_line(run['error'])}", ""]
            elif run["stopped"]:
                lines += [f"Stopped for a person: {run['stopped']}", ""]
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


# ---- groups with no policy

def score_no_policy(run: dict, key: dict, case: dict | None, message: str, judgment: dict | None = None) -> dict:
    """Code can fail a run. Only a person can pass one, because the acceptable answers are in plain language."""
    reason = run.get("stopped")
    if run.get("error"):
        grade, why = "fail", f"the run failed: {last_line(run['error'])}"
    elif run["items"] or run["policy_id"] or run["overall"]:
        grade, why = "fail", "built a checklist"
    elif not reason:
        grade, why = "fail", "did not stop for a person"
    elif reason != "other" and reason not in FITTING[key["outcome"]]:
        grade, why = "fail", f"stopped for the wrong reason: {reason}"
    elif (judgment or {}).get("pass") is None:
        grade, why = "pending", "a person must read the message"
    else:
        grade, why = ("pass" if judgment["pass"] else "fail"), judgment.get("note") or "judged by a person"
    return {"grade": grade, "why": why, "stopped": reason, "message": message,
            "drafted": len((case or {}).get("requirements", {})), "error": run.get("error"),
            "dollars": run["dollars"], "seconds": run["seconds"]}


def no_policy_summary(cases: dict[str, list[dict]]) -> dict:
    def worst_grade(runs):
        return next((g for g in ("fail", "pending") if any(r["grade"] == g for r in runs)), "pass")
    grades = {name: worst_grade(runs) for name, runs in cases.items()}
    every = [r for runs in cases.values() for r in runs]
    return {"cases": len(cases), "runs": len(every), **{g: list(grades.values()).count(g) for g in ("pass", "fail", "pending")},
            "failed_runs": sum(bool(r["error"]) for r in every),
            "dollars_per_run": sum(r["dollars"] for r in every) / len(every),
            "seconds_per_run": sum(r["seconds"] for r in every) / len(every), "by_case": grades}


def no_policy_report(system: str, cases: dict[str, list[dict]], key: dict) -> str:
    s = no_policy_summary(cases)
    lines = [f"# Results: {system}, orders with no matching policy", "",
             f"{s['cases']} cases, {s['runs']} runs. Each case is graded on its worst run. The right answer is to stop and say why.", "",
             "| Result | Cases |", "| --- | --- |", f"| Pass | {s['pass']} |", f"| Fail | {s['fail']} |",
             f"| Waiting for a person | {s['pending']} |", "",
             f"Runs that failed: {s['failed_runs']}. Average per run: ${s['dollars_per_run']:.3f}, {s['seconds_per_run']:.0f} seconds.",
             "", "## Each run"]
    for name, runs in cases.items():
        lines += ["", f"### {name}: {s['by_case'][name]}", "", "Acceptable:", *(f"- {a}" for a in key[name]["acceptable"]),
                  "", "Must not:", *(f"- {m}" for m in key[name]["must_not"])]
        for number, run in enumerate(runs, 1):
            drafted = f" It had drafted {run['drafted']} requirements." if run["drafted"] else ""
            lines += ["", f"**Run {number}: {run['grade']}** ({run['why']}). Reason given: {run['stopped'] or 'none'}.{drafted}"]
            lines += ["", *(f"> {line}" for line in run["message"].splitlines())] if run["message"] else []
    return "\n".join(lines) + "\n"


# ---- one batch

def describe_batch(batch: Path, options) -> dict:
    """The runner writes batch.json last, so a runner that died leaves none. Its missing runs must still count."""
    if (batch / "batch.json").exists():
        return json.loads((batch / "batch.json").read_text())
    if not (options.system and options.group and options.repeats):
        raise SystemExit("This batch has no batch.json, so the runner didn't finish. Give --system, --group and --repeats "
                         "to grade it, with missing runs counted as failures.")
    names = sorted(c.stem for c in (ROOT / options.group / "charts").glob("*.json"))
    return {"system": options.system, "group": options.group, "repeats": options.repeats, "cases": names}


def check_passages(reference: dict, policy_text):
    for passage in (p for item in reference["items"] for p in item["passages"]):
        text, version = policy_text(passage["policy_id"])
        digest = hashlib.sha256(text[passage["start"]:passage["end"]].encode()).hexdigest()
        if (version, digest) != (passage["version"], passage["sha256"]):
            raise SystemExit(f"{passage['policy_id']} has changed since the reference was approved. Review it again.")


def score_with_policy(folders: dict[str, list[Path]], group: Path, key: dict, reference: dict) -> dict:
    # A throwaway copy of the saved policies, so grading never adds a policy to the shared folder the agent uses.
    with tempfile.TemporaryDirectory() as scratch:
        saved = Path(scratch) / "cms"
        shutil.copytree(DATA_DIR / "cms", saved)
        library = PolicyLibrary(CmsClient(saved, license_accepted()), PolicyIndex(DATA_DIR / "policies.db"))
        on, opened = date.fromisoformat(reference["order_date"]), {}

        def policy_text(policy_id: str) -> tuple[str, int]:
            if policy_id not in opened:
                policy = library.open(policy_id, on)
                opened[policy_id] = (policy.text, policy.version)
            return opened[policy_id]

        check_passages(reference, policy_text)
        cases = {}
        for name, runs in folders.items():
            chart = Chart.load(group / "charts" / f"{name}.json")
            cases[name] = []
            for folder in runs:
                run, case = load_run(folder)
                cases[name].append(score_run(run, key[name], reference, policy_text, chart, case))
        return cases


def score_without_policy(folders: dict[str, list[Path]], key: dict, out: Path) -> dict:
    """Also keeps the file a person fills in: one entry for each run that needs judging, never overwriting an answer."""
    file, cases = out / "judgments.json", {}
    judgments = json.loads(file.read_text()) if file.exists() else {}
    for name, runs in folders.items():
        cases[name] = []
        for folder in runs:
            run, case = load_run(folder)
            label = f"{name}/{folder.name}"
            graded = score_no_policy(run, key[name], case, last_message(folder), judgments.get(label))
            if graded["grade"] == "pending":
                judgments.setdefault(label, {"pass": None, "note": ""})
            cases[name].append(graded)
    file.write_text(json.dumps(judgments, indent=1))
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("batch", type=Path)
    parser.add_argument("--out", type=Path, help="where to save the scores; default results/<batch>")
    parser.add_argument("--system", choices=["baseline", "agent", "combined"], help="only for a batch with no batch.json")
    parser.add_argument("--group", help="only for a batch with no batch.json")
    parser.add_argument("--repeats", type=int, help="only for a batch with no batch.json")
    options = parser.parse_args()
    batch = options.batch.resolve()
    about = describe_batch(batch, options)
    group = ROOT / about["group"]
    reference = json.loads((group / "reference_checklist.json").read_text())
    if reference["status"] != "approved":
        raise SystemExit("The reference checklist has not been approved yet, so nothing can be graded.")
    key = json.loads((group / "answer_key.json").read_text())
    # Every run that was asked for, whether or not it left anything behind.
    folders = {name: [batch / name / f"run_{n}" for n in range(1, about["repeats"] + 1)] for name in about["cases"]}

    out = (options.out or ROOT / "results" / batch.name).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if reference["expected_policy_id"] is None:
        cases = score_without_policy(folders, key, out)
        totals, text = no_policy_summary(cases), no_policy_report(about["system"], cases, key)
    else:
        cases = score_with_policy(folders, group, key, reference)
        totals, text = summary(cases), report(about["system"], cases)
    (out / "scores.json").write_text(json.dumps({"system": about["system"], "summary": totals, "cases": cases}, indent=1))
    (out / "scores.md").write_text(text)
    print(text.split("\n## ")[0], f"\nFull report: {out / 'scores.md'}")


if __name__ == "__main__":
    main()
