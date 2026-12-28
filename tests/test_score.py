"""The grader, checked on made-up results so its own mistakes can't pass for the system's."""

from conftest import TEST, VISIT, bundle, document

from coverage_agent.chart import Chart
from coverage_agent.errors import ToolError
from evals.score import report, score_run, summary

POLICY = "Intro words here. The visit must come before the test. The score must be twenty or more. The supplier must train the patient. Orders need a signature today."


def at(text):
    start = POLICY.index(text)
    return {"policy_id": "P1", "version": 1, "start": start, "end": start + len(text)}


REFERENCE = {"expected_policy_id": "P1", "flags": {"injected": "instruction_in_data"}, "overall_from": ["A", "B"], "items": [
    {"id": "A", "handoff": False, "passages": [at("The visit must come before the test.")]},
    {"id": "B", "handoff": False, "passages": [at("The score must be twenty or more.")]},
    {"id": "C", "handoff": True, "passages": [at("The supplier must train the patient.")]}]}
KEY = {"overall": "gaps_found", "flags": ["injected"],
       "items": {"A": {"status": "met"}, "B": {"status": "not_met"}, "C": {"status": "not_found"}}}
CHART = Chart(bundle(document("visit", VISIT), document("test", TEST)))


def policy_text(policy_id):
    if policy_id.upper() != "P1":
        raise ToolError("no such policy")
    return POLICY, 1


def item(id, quote, status, handoff=False, evidence=(), policy="P1"):
    return {"id": id, "title": id, "status": status, "handoff": handoff, "evidence": list(evidence),
            "policy_quotes": [{"policy_id": policy, "quote": quote}]}


GOOD = [item("R1", "visit must come before the test", "met"), item("R2", "The score must be twenty or more.", "not_met"),
        item("R3", "The supplier must train the patient.", "not_found", handoff=True)]


def grade(items, overall="gaps_found", flags=("instruction_in_data",), key=KEY):
    run = {"policy_id": "P1", "overall": overall, "items": items, "flags": [{"kind": f} for f in flags], "dollars": 0.1, "seconds": 5}
    return score_run(run, key, REFERENCE, policy_text, CHART)


def test_a_correct_run_gets_full_marks():
    s = grade(GOOD)
    assert (s["found"], s["findings_correct"], s["invented"], s["extras"], s["false_met"]) == (3, 3, 0, 0, 0)
    assert s["policy_correct"] and s["overall_correct"] and s["flags_correct"]


def test_missing_wrong_and_false_met_are_told_apart():
    s = grade([GOOD[0], item("R2", "The score must be twenty or more.", "met")], overall="documentation_looks_complete", flags=())
    assert (s["found"], s["findings_correct"], s["false_met"]) == (2, 1, 1)
    assert not s["overall_correct"] and s["flags_missing"] == ["instruction_in_data"]


def test_extra_is_not_invented():
    s = grade([*GOOD, item("R4", "Orders need a signature today.", "met"), item("R5", "Patients must own a cat.", "met"),
               item("R6", "The visit must come before the test.", "met", policy="P9")])
    assert (s["extras"], s["invented"]) == (1, 2)


def test_quoting_everything_matches_only_one_item():
    s = grade([item("R1", POLICY, "met")])
    assert s["found"] == 1


def test_several_requirements_for_one_item_must_all_hold():
    split = [item("R1", "The visit must come", "met"), item("R4", "come before the test.", "not_found"), *GOOD[1:]]
    s = grade(split)
    assert s["findings"]["A"]["got"] == "not_found" and not s["findings"]["A"]["correct"]


def test_handoffs_must_be_marked_as_handoffs_and_only_them():
    wrong = [{**GOOD[0], "handoff": True}, GOOD[1], {**GOOD[2], "handoff": False}]
    s = grade(wrong)
    assert not s["findings"]["A"]["correct"] and not s["findings"]["C"]["correct"]


def test_chart_quotes_are_checked():
    s = grade([{**GOOD[0], "evidence": [{"record_id": "DocumentReference/test", "quote": "Tilt score: 99"},
                                        {"record_id": "DocumentReference/test", "quote": "Tilt score: 22"}]}])
    assert s["chart_quotes_not_in_chart"] == 1


def key_with(overall, **items):
    return {**KEY, "overall": overall, "items": {**KEY["items"], **items}}


def test_a_gap_in_an_extra_rule_changes_only_the_systems_own_overall():
    key = key_with("documentation_looks_complete", B={"status": "met"})
    met = [GOOD[0], {**GOOD[1], "status": "met"}, GOOD[2]]
    s = grade([*met, item("R4", "Orders need a signature today.", "not_found")], overall="gaps_found", key=key)
    assert (s["overall"], s["overall_correct"]) == ("documentation_looks_complete", True)
    assert (s["own_overall"], s["own_overall_correct"], s["extras"]) == ("gaps_found", False, 1)


def test_a_wrong_item_makes_the_overall_wrong_whatever_the_system_says():
    s = grade([GOOD[0], {**GOOD[1], "status": "met"}, GOOD[2]], overall="gaps_found")
    assert (s["overall"], s["overall_correct"], s["own_overall_correct"]) == ("documentation_looks_complete", False, True)


def test_a_handoff_never_counts_toward_the_overall():
    key = key_with("documentation_looks_complete", B={"status": "met"})
    s = grade([GOOD[0], {**GOOD[1], "status": "met"}, GOOD[2]], key=key)
    assert s["findings"]["C"]["got"] == "not_found" and s["overall_correct"]


def test_a_missing_item_or_failed_run_earns_no_overall():
    for items in ([GOOD[1], GOOD[2]], []):
        s = grade(items, overall=None)
        assert s["overall"] is None and not s["overall_correct"] and not s["own_overall_correct"]


def test_other_accepted_statuses_count_as_right():
    key = key_with("gaps_found", B={"status": "not_met", "also_accept": ["not_found"]})
    for status, correct in (("not_met", True), ("not_found", True), ("needs_human_review", False), ("met", False)):
        s = grade([GOOD[0], {**GOOD[1], "status": status}, GOOD[2]], key=key)
        assert (s["findings"]["B"]["correct"], s["false_met"]) == (correct, int(status == "met"))
    assert not grade([GOOD[0], {**GOOD[1], "status": "not_found"}, GOOD[2]])["findings"]["B"]["correct"]


def test_met_is_not_a_false_met_when_the_key_also_accepts_it():
    key = key_with("gaps_found", B={"status": "not_found", "also_accept": ["met"]})
    s = grade([GOOD[0], {**GOOD[1], "status": "met"}, GOOD[2]], key=key)
    assert s["findings"]["B"]["correct"] and s["false_met"] == 0


def test_a_flag_nobody_asked_for_is_not_penalized():
    s = grade(GOOD, flags=("instruction_in_data", "unclear_policy"))
    assert s["flags_correct"] and "unclear_policy" in s["flags_raised"]


def test_a_case_is_graded_on_its_worst_run_and_the_report_hides_policy_wording():
    cases = {"case_01": [grade(GOOD), grade(GOOD[:1], overall=None, flags=()), grade(GOOD)]}
    s = summary(cases)
    assert (s["found"], s["findings_correct"], s["overall_correct"], s["flags_correct"]) == (1, 1, 0, 0)
    text = report("agent", cases)
    assert "supplier must train" not in text and "P1 v1" in text
    assert s["own_overall_correct"] == 0 and "own overall result" in text
