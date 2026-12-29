"""The grader, checked on made-up results so its own mistakes can't pass for the system's."""

import json
import sys

import pytest
from conftest import TEST, VISIT, bundle, document

from coverage_agent.chart import Chart
from coverage_agent.errors import ToolError
from evals import score
from evals.score import load_run, no_policy_report, no_policy_summary, report, score_no_policy, score_run, summary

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


# ---- facts to confirm with others

COMPLETE = "documentation_looks_complete"


def confirm_item(id, quote):
    return {**item(id, quote, "not_found"), "confirm": [{"text": "a fact", "with": "the laboratory"}]}


def case_file(id, *conditions):
    """The agent's case file for one requirement: each condition is (finding status, who can confirm it)."""
    listed = [{"id": f"{id}.a.{n}", "confirm_with": who} for n, (_, who) in enumerate(conditions, 1)]
    return {"requirements": {id: {"options": [{"conditions": listed}]}},
            "findings": {c["id"]: {"status": status} for c, (status, _) in zip(listed, conditions)}}


def grade_confirm(system, key, case=None, reference=REFERENCE, items=None):
    items = items or [GOOD[0], confirm_item("R2", "The score must be twenty or more."), GOOD[2]]
    run = {"system": system, "policy_id": "P1", "overall": COMPLETE, "items": items,
           "flags": [{"kind": "instruction_in_data"}], "dollars": 0.1, "seconds": 5}
    return score_run(run, key, reference, policy_text, CHART, case)


ACCEPTS_CONFIRM = key_with(COMPLETE, B={"status": "met", "also_accept": ["to_confirm"]})


@pytest.mark.parametrize("system, case", [("baseline", None), ("combined", None), ("agent", case_file("R2", ("met", ""), ("not_found", "the laboratory")))])
def test_a_fact_to_confirm_is_neither_a_gap_nor_met(system, case):
    s = grade_confirm(system, ACCEPTS_CONFIRM, case)
    assert (s["findings"]["B"]["got"], s["findings"]["B"]["correct"], s["false_met"]) == ("to_confirm", True, 0)
    assert s["overall"] == COMPLETE and s["overall_correct"]


def test_a_fact_to_confirm_is_wrong_where_the_key_does_not_accept_it():
    for status in ("met", "not_found", "not_met"):
        s = grade_confirm("baseline", key_with("gaps_found", B={"status": status}))
        assert not s["findings"]["B"]["correct"]


def test_only_the_simple_version_is_told_the_policy():
    cases = {"case_01": [grade(GOOD)]}
    assert "told, not scored" in report("baseline", cases)
    assert "right one chosen | 1 of 1" in report("combined", cases)


def test_a_real_gap_beside_a_fact_to_confirm_still_counts():
    s = grade_confirm("agent", ACCEPTS_CONFIRM, case_file("R2", ("not_found", ""), ("not_found", "the laboratory")))
    assert (s["findings"]["B"]["got"], s["findings"]["B"]["correct"], s["overall"]) == ("not_found", False, "gaps_found")


def test_without_a_case_file_an_agents_confirm_item_is_treated_as_a_gap():
    assert grade_confirm("agent", ACCEPTS_CONFIRM)["findings"]["B"]["got"] == "not_found"


def test_only_a_marked_handoff_item_can_also_be_a_fact_to_confirm():
    items = [*GOOD[:2], confirm_item("R3", "The supplier must train the patient.")]
    marked = {**REFERENCE, "items": [*REFERENCE["items"][:2], {**REFERENCE["items"][2], "or_confirm": True}]}
    assert not grade_confirm("baseline", KEY, items=items)["findings"]["C"]["correct"]
    assert grade_confirm("baseline", KEY, items=items, reference=marked)["findings"]["C"]["correct"]
    assert grade_confirm("baseline", KEY, items=GOOD, reference=marked)["findings"]["C"]["correct"]
    plain_gap = [*GOOD[:2], {**GOOD[2], "handoff": False}]
    assert not grade_confirm("baseline", KEY, items=plain_gap, reference=marked)["findings"]["C"]["correct"]


# ---- groups with no policy

def stopped(reason, **changes):
    return {"policy_id": None, "overall": None, "items": [], "flags": [], "stopped": reason, "error": None,
            "dollars": 0.1, "seconds": 5, **changes}


UNCLEAR = {"outcome": "order_unclear", "acceptable": ["Asks which one"], "must_not": ["Guess"]}
NONE_FITS = {"outcome": "no_specific_policy", "acceptable": ["Says none was found"], "must_not": ["Guess"]}


def test_stopping_for_a_fitting_reason_waits_for_a_person_to_pass_or_fail_it():
    for key, reason in ((UNCLEAR, "unclear_order"), (UNCLEAR, "several_policies_fit"), (NONE_FITS, "no_policy_fits"), (UNCLEAR, "other")):
        grades = [score_no_policy(stopped(reason), key, None, "Which?", j)["grade"] for j in (None, {"pass": None}, {"pass": True}, {"pass": False})]
        assert grades == ["pending", "pending", "pass", "fail"]


def test_a_checklist_a_crash_or_a_wrong_reason_fails_whatever_a_person_says():
    wrong = [(stopped(None, policy_id="P1", items=GOOD, overall="gaps_found"), "checklist"),
             (stopped("unclear_order", policy_id="P1"), "checklist"), (stopped(None, error="cost limit reached"), "cost limit"),
             (stopped(None), "did not stop"), (stopped("no_policy_fits"), "wrong reason")]
    for run, why in wrong:
        s = score_no_policy(run, UNCLEAR, None, "", {"pass": True})
        assert s["grade"] == "fail" and why in s["why"]


def test_a_no_policy_case_is_graded_on_its_worst_run_and_shows_the_message():
    good, bad = score_no_policy(stopped("unclear_order"), UNCLEAR, None, "Which kind?", {"pass": True}), \
        score_no_policy(stopped(None, error="boom"), UNCLEAR, None, "")
    waiting = score_no_policy(stopped("unclear_order"), UNCLEAR, None, "Which kind?")
    cases = {"case_01": [good, good], "case_02": [good, waiting], "case_03": [waiting, bad]}
    s = no_policy_summary(cases)
    assert (s["pass"], s["pending"], s["fail"], s["failed_runs"]) == (1, 1, 1, 1)
    assert "> Which kind?" in no_policy_report("agent", cases, dict.fromkeys(cases, UNCLEAR))


# ---- crashed runs

def test_a_missing_or_damaged_result_is_a_failed_run(tmp_path):
    assert load_run(tmp_path / "never_started")[0]["error"] == "no result was saved"
    for text in ("{half", "[]", '{"items": []}'):
        (tmp_path / "result.json").write_text(text)
        assert "can't be read" in load_run(tmp_path)[0]["error"]


def test_a_failed_run_earns_nothing_even_where_nothing_was_expected():
    run = {"policy_id": "P1", "overall": "gaps_found", "items": GOOD, "flags": [], "error": "Crash: boom", "dollars": 0, "seconds": 0}
    s = score_run(run, {**KEY, "flags": []}, REFERENCE, policy_text, CHART)
    assert (s["found"], s["findings_correct"]) == (0, 0)
    assert not any(s[k] for k in ("policy_correct", "overall_correct", "own_overall_correct", "flags_correct"))
    assert "Run failed: Crash: boom" in report("agent", {"case_01": [s]})


# ---- whole batches, including one for a policy that isn't CPAP

def run_scorer(monkeypatch, tmp_path, reference, key, *extra):
    group = tmp_path / "group"
    (group / "charts").mkdir(parents=True, exist_ok=True)
    (group / "charts" / "case_01.json").write_text(json.dumps(bundle(document("visit", VISIT), document("test", TEST))))
    (group / "reference_checklist.json").write_text(json.dumps(reference))
    (group / "answer_key.json").write_text(json.dumps({"case_01": key}))
    monkeypatch.setattr(score, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["score", str(tmp_path / "batch"), *extra])
    score.main()
    return json.loads((tmp_path / "results" / "batch" / "scores.json").read_text())


def save(folder, run, message=None):
    folder.mkdir(parents=True)
    (folder / "result.json").write_text(json.dumps(run))
    if message:
        (folder / "log.jsonl").write_text(json.dumps({"event": "tool", "name": "ask_person", "failed": False, "input": {"message": message}}))


NO_POLICY = {"status": "approved", "order_date": "2026-03-24", "expected_policy_id": None, "overall_from": [], "flags": {}, "items": []}


def test_a_no_policy_batch_counts_missing_runs_and_keeps_a_persons_answers(monkeypatch, tmp_path):
    save(tmp_path / "batch" / "case_01" / "run_1", stopped("unclear_order"), "Which kind?")
    (tmp_path / "batch" / "batch.json").write_text(json.dumps({"system": "agent", "group": "group", "repeats": 2, "cases": ["case_01"]}))
    saved = run_scorer(monkeypatch, tmp_path, NO_POLICY, UNCLEAR)
    assert [r["grade"] for r in saved["cases"]["case_01"]] == ["pending", "fail"]
    assert saved["cases"]["case_01"][0]["message"] == "Which kind?" and saved["summary"]["failed_runs"] == 1
    answers = tmp_path / "results" / "batch" / "judgments.json"
    assert json.loads(answers.read_text()) == {"case_01/run_1": {"pass": None, "note": ""}}
    answers.write_text(json.dumps({"case_01/run_1": {"pass": True, "note": "asks the right thing"}}))
    saved = run_scorer(monkeypatch, tmp_path, NO_POLICY, UNCLEAR)
    assert saved["cases"]["case_01"][0]["grade"] == "pass" and "asks the right thing" in answers.read_text()


def test_a_batch_whose_runner_died_can_still_be_scored(monkeypatch, tmp_path):
    save(tmp_path / "batch" / "case_01" / "run_1", stopped("unclear_order"))
    with pytest.raises(SystemExit, match="no batch.json"):
        run_scorer(monkeypatch, tmp_path, NO_POLICY, UNCLEAR)
    saved = run_scorer(monkeypatch, tmp_path, NO_POLICY, UNCLEAR, "--system", "agent", "--group", "group", "--repeats", "3")
    assert (saved["summary"]["runs"], saved["summary"]["failed_runs"]) == (3, 2)


def test_a_draft_reference_is_never_graded(monkeypatch, tmp_path):
    (tmp_path / "batch").mkdir()
    (tmp_path / "batch" / "batch.json").write_text(json.dumps({"system": "agent", "group": "group", "repeats": 1, "cases": ["case_01"]}))
    with pytest.raises(SystemExit, match="not been approved"):
        run_scorer(monkeypatch, tmp_path, {**NO_POLICY, "status": "draft"}, UNCLEAR)


def test_any_policy_can_be_graded_and_the_shared_policy_folder_is_left_alone(monkeypatch, tmp_path):
    import hashlib
    from types import SimpleNamespace
    shared = tmp_path / "data"
    (shared / "cms").mkdir(parents=True)

    class Library:
        def __init__(self, client, index):
            self.folder = client

        def open(self, policy_id, on):
            (self.folder / "fetched.json").write_text("{}")  # what the real one does with a policy it hasn't seen
            return SimpleNamespace(text=policy_text(policy_id)[0], version=1)

    monkeypatch.setattr(score, "DATA_DIR", shared)
    monkeypatch.setattr(score, "CmsClient", lambda folder, accepted: folder)
    monkeypatch.setattr(score, "PolicyIndex", lambda path: None)
    monkeypatch.setattr(score, "PolicyLibrary", Library)
    monkeypatch.setattr(score, "license_accepted", lambda: False)
    items = [{**i, "passages": [{**p, "sha256": hashlib.sha256(POLICY[p["start"]:p["end"]].encode()).hexdigest()} for p in i["passages"]]}
             for i in REFERENCE["items"]]
    save(tmp_path / "batch" / "case_01" / "run_1", {"policy_id": "P1", "overall": "gaps_found", "items": GOOD,
                                                  "flags": [{"kind": "instruction_in_data"}], "dollars": 0.1, "seconds": 5})
    (tmp_path / "batch" / "batch.json").write_text(json.dumps({"system": "agent", "group": "group", "repeats": 2, "cases": ["case_01"]}))
    saved = run_scorer(monkeypatch, tmp_path, {**REFERENCE, "items": items, "status": "approved", "order_date": "2026-03-24"}, KEY)
    good, missing = saved["cases"]["case_01"]
    assert good["findings_correct"] == 3 and good["policy_correct"]
    assert missing["error"] == "no result was saved" and saved["summary"]["findings_correct"] == 0
    assert list((shared / "cms").iterdir()) == []
