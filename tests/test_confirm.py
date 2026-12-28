"""Facts only another organization can confirm: listed for follow-up, but never used to hide a gap."""

import pytest

from coverage_agent.approve import headline, report_items, show_checklist, show_findings
from coverage_agent.baseline import Report, result
from coverage_agent.errors import ToolError

RULE = "The in-person visit takes place before the tilt test"
TEST = "DocumentReference/test"
LAB = "the tilt lab"


def save(box, kind, body):
    return box.call("save", {"requirement": None, "finding": None, "flag": None, kind: body})


def requirement(box, *conditions, **changes):
    return save(box, "requirement", {
        "replaces": None, "title": "Valid test", "policy_quotes": [{"policy_id": "L90001", "quote": RULE}],
        "responsible": "ordering_practice", "due": "by_order",
        "options": [{"label": "only", "conditions": [{"text": t, "needs_comparison": False, "confirm_with": who}
                                                     for t, who in conditions]}], **changes})


def finding(box, condition, status, *quotes):
    return save(box, "finding", {"condition_id": condition, "status": status, "explanation": "Because.",
                                 "evidence": [{"record_id": r, "quote": q} for r, q in quotes], "comparison_ids": []})


@pytest.fixture
def mixed(make_box):
    """One requirement holding a fact the practice can show and one that only the lab can."""
    def make(**changes):
        box = make_box()
        box.call("read_policy", {"policy_id": "L90001", "section": None})
        requirement(box, ("A tilt test was done", None), ("The lab is certified", LAB), **changes)
        box.call("ask_person", {"reason": "approve_checklist", "message": "Check.", "policy_id": "L90001"})
        box.call("search_chart", {"words": "certified", "record_type": None, "date_from": None, "date_to": None})
        return box
    return make


def test_silence_about_an_outside_fact_is_listed_but_is_not_a_gap(mixed):
    box = mixed()
    finding(box, "R1.a.1", "met", (TEST, "Tilt score: 22"))
    finding(box, "R1.a.2", "not_found")
    report = box.case.report()
    assert report["overall"] == "documentation_looks_complete" and report["missing"] == []
    assert report["to_confirm"] == [{"text": "The lab is certified", "with": LAB}]
    # Still not called met, because nobody has confirmed it.
    item = report_items(box.case)[0]
    assert item["status"] == "not_found" and item["confirm"] == report["to_confirm"]
    screen = "\n".join(show_findings(box.case.snapshot()))
    assert "looks complete. 1 item to confirm with others" in screen and f"Confirm with {LAB}" in screen


def test_a_gap_beside_an_outside_fact_is_still_a_gap(mixed):
    box = mixed()
    finding(box, "R1.a.1", "not_found")
    finding(box, "R1.a.2", "not_found")
    report = box.case.report()
    assert report["overall"] == "gaps_found" and len(report["missing"]) == 1
    assert report["to_confirm"]  # the follow-up is still worth listing


@pytest.mark.parametrize("status, overall", [("not_met", "gaps_found"), ("needs_human_review", "needs_human_review")])
def test_a_chart_that_disagrees_or_conflicts_is_not_excused(mixed, status, overall):
    box = mixed()
    finding(box, "R1.a.1", "met", (TEST, "Tilt score: 22"))
    finding(box, "R1.a.2", status, (TEST, "TILT TEST"))
    assert box.case.report()["overall"] == overall and box.case.report()["to_confirm"] == []


@pytest.mark.parametrize("status, overall, listed", [
    ("not_found", "documentation_looks_complete", 1), ("not_met", "gaps_found", 0)])
def test_calling_it_someone_elses_job_does_not_hide_it(mixed, status, overall, listed):
    box = mixed(responsible="other")
    finding(box, "R1.a.1", "met", (TEST, "Tilt score: 22"))
    finding(box, "R1.a.2", status, *([(TEST, "TILT TEST")] if status == "not_met" else []))
    report = box.case.report()
    assert report["overall"] == overall and len(report["to_confirm"]) == listed and report["handoffs"] == []


def test_the_label_cannot_change_after_approval(mixed):
    with pytest.raises(ToolError, match="locked"):
        requirement(mixed(), ("A tilt test was done", LAB), replaces="R1")


def test_the_person_sees_the_label_before_approving(mixed):
    box = mixed()
    details = {"title": "T", "policy_id": "L90001", "version": 3, "notes": [], "requirements": box.case.requirements}
    assert f"confirm with: {LAB}" in "\n".join(show_checklist(details))


def test_a_label_needs_a_name(make_box):
    box = make_box()
    box.call("read_policy", {"policy_id": "L90001", "section": None})
    with pytest.raises(ToolError, match="confirm_with"):
        requirement(box, ("The lab is certified", " "))


def test_a_handoff_is_not_listed_twice(mixed):
    box = mixed(responsible="supplier", due="after_order")
    finding(box, "R1.a.1", "not_found")
    finding(box, "R1.a.2", "not_found")
    report = box.case.report()
    assert len(report["handoffs"]) == 1 and report["to_confirm"] == []


def test_both_versions_report_it_the_same_way(mixed):
    box = mixed()
    finding(box, "R1.a.1", "met", (TEST, "Tilt score: 22"))
    finding(box, "R1.a.2", "not_found")
    simple = result(Report.model_validate({"overall": "documentation_looks_complete", "flags": [], "requirements": [{
        "title": "The lab is certified", "policy_quotes": [], "responsible": "ordering_practice", "due": "by_order",
        "status": "not_found", "explanation": "", "evidence": [], "confirm_with": LAB}]}), "L90001")["items"][0]
    agent = report_items(box.case)[0]
    assert set(simple) == set(agent) and simple["confirm"] == agent["confirm"] and simple["status"] == agent["status"]


def test_headline_counts():
    assert headline("gaps_found", 0) == "gaps found"
    assert headline("gaps_found", 2) == "gaps found. 2 items to confirm with others"
