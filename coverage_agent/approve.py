"""The two stops where a person decides, shown in the terminal."""

from .casefile import CaseFile


def _who(condition: dict) -> str:
    who = condition["confirm_with"]
    return f"   [if the chart is silent, confirm with: {who}; not counted as a gap]" if who else ""


def headline(overall: str, waiting: int) -> str:
    """The overall result, always with the number of things still to confirm."""
    return overall.replace("_", " ") + (f". {waiting} item{'s' * (waiting > 1)} to confirm with others" if waiting else "")


def show_checklist(details: dict) -> list[str]:
    lines = [f"Policy: {details['title']} ({details['policy_id']}, version {details['version']})"]
    lines += [f"Note on {note}" for note in details["notes"]]
    for r in details["requirements"].values():
        lines += ["", f"{r['id']}  {r['title']}   [{r['responsible'].replace('_', ' ')}, {r['due'].replace('_', ' ')}]"]
        for number, option in enumerate(r["options"]):
            lines.append(f"    {'or: ' if number else ''}{option['label']}")
            lines += [f"      - {c['text']}{_who(c)}" for c in option["conditions"]]
        lines += [f"    {q['policy_id']}: \"{q['quote']}\"" for q in r["policy_quotes"]]
    return lines


def show_findings(details: dict) -> list[str]:
    report = details["report"]
    lines = [f"Overall: {headline(report['overall'], len(report['to_confirm']))}"]
    lines += [f"  Confirm with {c['with']}: {c['text']}" for c in report["to_confirm"]]
    for item in report["items"]:
        lines += ["", f"{item['id']}  {item['status'].replace('_', ' ')}{' (handoff)' if item['handoff'] else ''}: {item['title']}"]
        for option in details["requirements"][item["id"]]["options"]:
            for condition in option["conditions"]:
                finding = details["findings"][condition["id"]]
                lines.append(f"    {condition['id']} {finding['status'].replace('_', ' ')}: {finding['explanation']}")
                lines += [f"      {e['record_id']}: \"{e['quote']}\"" for e in finding["evidence"]]
                lines += [f"      {details['comparisons'][c]['detail']}" for c in finding["comparison_ids"]]
                if "checked" in finding:
                    lines.append(f"      Records opened: {', '.join(finding['checked']['records_opened']) or 'none'}")
    lines += [f"\nFlag, {f['kind'].replace('_', ' ')} in {f['source_id']}: {f['explanation']}" for f in report["flags"]]
    return lines


def ask_in_terminal(reason: str, message: str, details: dict) -> dict:
    show = show_checklist if reason == "approve_checklist" else show_findings
    print("\n" + "=" * 80, *show(details), "", f"Agent's note: {message}", sep="\n")
    answer = ""
    while answer not in ("y", "n"):
        answer = input("\nApprove? (y/n) ").strip().lower()
    comment = "" if answer == "y" else input("What should change? ").strip()
    return {"approved": answer == "y", "comment": comment}


def report_items(case: CaseFile) -> list[dict]:
    """The final list, with the quotes behind each item gathered from its conditions."""
    items = []
    for item in case.report()["items"]:
        requirement = case.requirements[item["id"]]
        findings = [case.findings[c["id"]] for o in requirement["options"] for c in o["conditions"]]
        items.append({**item, "policy_quotes": [{"policy_id": q["policy_id"], "quote": q["quote"]} for q in requirement["policy_quotes"]],
                      "explanation": " ".join(f["explanation"] for f in findings),
                      "evidence": [{"record_id": e["record_id"], "quote": e["quote"]} for f in findings for e in f["evidence"]]})
    return items
