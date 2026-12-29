"""The combined version: a scripted policy search, then the simple version's real code with a scripted reply."""

import json

import pytest
from conftest import TEST, VISIT, bundle, document
from test_agent import SETTINGS, FakeClient, reply

from coverage_agent import baseline
from coverage_agent.combined import PolicyFinder, PolicyToolbox, check_chart, combine, show_check, show_policy, tools
from coverage_agent.chart import Chart
from coverage_agent.errors import ToolError
from coverage_agent.replay import show
from coverage_agent.runlog import RunLog, read
from coverage_agent.tools import auto_approve

LIMITS = {"steps": 5, "minutes": 5, "dollars": 0.5}
READ = reply(("read_policy", {"policy_id": "L90001", "section": None}))


def ask(reason, policy_id=""):
    return reply(("ask_person", {"reason": reason, "message": f"Because {reason}.", "policy_id": policy_id}))


CHOOSE = ask("approve_policy", "L90001")
GOOD = "The in-person visit takes place before the tilt test"


def report(quote=GOOD, stop="end_turn"):
    message = reply(stop=stop)
    message.content[0].text = json.dumps({
        "requirements": [{"title": "Visit before test", "policy_quotes": [{"policy_id": "L90001", "quote": quote}],
                          "responsible": "ordering_practice", "due": "by_order", "status": "met", "explanation": "It came first.",
                          "evidence": [{"record_id": "DocumentReference/visit", "quote": "Date of visit: 2025-01-10"}],
                          "confirm_with": ""}],
        "overall": "documentation_looks_complete", "flags": []})
    return message


@pytest.fixture
def start(index, library, tmp_path, monkeypatch):
    """Returns run(search replies, check reply, approver) -> (result, search client, check client)."""
    def run(replies, checked=None, approver=auto_approve, documents=(), **limits):
        documents = documents or (document("visit", VISIT, "2025-01-10"), document("test", TEST))
        path = tmp_path / "chart.json"
        path.write_text(json.dumps(bundle(*documents)))
        checker = FakeClient([checked] if checked else [])
        monkeypatch.setattr(baseline, "PolicyIndex", lambda *_: index)
        monkeypatch.setattr(baseline, "PolicyLibrary", lambda *_: library)
        monkeypatch.setattr(baseline.anthropic, "Anthropic", lambda **_: checker)
        box, client = PolicyToolbox(Chart.load(path), index, library, approver), FakeClient(replies)
        settings = {**SETTINGS, "search_limits": {**LIMITS, **limits}}
        finder = PolicyFinder(box, client, settings, RunLog(tmp_path / "log.jsonl"))
        return combine(finder, lambda policy_id: check_chart(path, policy_id, tmp_path), approver), client, checker
    return run


def test_a_full_run_uses_the_chosen_policy_and_adds_up_both_steps(start, tmp_path):
    result, _, checker = start([READ, CHOOSE], report())
    assert (result["system"], result["policy_id"], result["overall"]) == ("combined", "L90001", "documentation_looks_complete")
    assert result["items"][0]["status"] == "met" and result["quote_warnings"] == [] and result["error"] is None
    # The check is the simple version's own request: its instructions, its format, the policy and the whole chart.
    assert checker.requests[0]["system"] == baseline.GUIDANCE and "output_config" in checker.requests[0]
    sent = json.dumps(checker.requests[0]["messages"])
    assert "levitating footrest" in sent and "Tilt score: 22" in sent
    search, check = result["by_step"]["search"], result["by_step"]["check"]
    assert (search["steps"], result["steps"]) == (2, 3)
    assert result["dollars"] == pytest.approx(search["dollars"] + check["dollars"]) and check["dollars"] > 0
    assert result["tokens"]["output"] == search["tokens"]["output"] + check["tokens"]["output"]
    # Nothing the scorer reads is missing, and both auto-approvals say nobody looked.
    assert {"policy_id", "overall", "items", "flags", "dollars", "seconds", "stopped", "message"} <= result.keys()
    approvals = [e for e in read(tmp_path / "log.jsonl") if e["event"] == "approval"]
    assert [a["reason"] for a in approvals] == ["approve_policy", "approve_findings"]
    assert all("No person" in a["answer"]["comment"] for a in approvals)


@pytest.mark.parametrize("reason", ["no_policy_fits", "several_policies_fit", "unclear_order", "other"])
def test_a_stop_skips_the_check_and_keeps_the_message(start, reason):
    result, _, checker = start([ask(reason)])
    assert (result["stopped"], result["message"]) == (reason, f"Because {reason}.")
    assert (result["policy_id"], result["overall"], result["items"]) == (None, None, [])
    assert checker.requests == [] and result["by_step"]["check"] is None and result["dollars"] > 0


def test_the_search_agent_gets_only_the_tools_it_needs(start):
    assert [t["name"] for t in tools()] == ["search_policies", "read_policy", "search_chart", "read_record", "ask_person"]
    assert all(t["strict"] for t in tools())
    _, client, _ = start([READ, reply(("save", {"requirement": None, "finding": None, "flag": None})), CHOOSE], report())
    assert client.requests[0]["tools"] == tools()
    refused = client.requests[2]["messages"][-1]["content"][0]
    assert refused["is_error"] and "no tool called 'save'" in refused["content"]


def test_a_policy_must_be_opened_and_named_before_it_can_be_chosen(make_box):
    box = make_box()
    box = PolicyToolbox(box.chart, box.index, box.library, auto_approve)
    for policy_id, why in (("L90001", "has not been opened"), ("", "Set policy_id")):
        with pytest.raises(ToolError, match=why):
            box.call("ask_person", {"reason": "approve_policy", "message": "This one.", "policy_id": policy_id})
    with pytest.raises(ToolError, match="Invalid input"):
        box.call("ask_person", {"reason": "approve_checklist", "message": "", "policy_id": ""})
    assert box.status == "running" and box.case.policy_id is None


def test_declining_the_policy_sends_the_comment_back(start):
    answers = iter([{"approved": False, "comment": "Look again."}, {"approved": True, "comment": ""}, {"approved": True, "comment": ""}])
    result, client, checker = start([READ, CHOOSE, CHOOSE], report(), approver=lambda *_: next(answers))
    assert "Look again." in client.requests[2]["messages"][-1]["content"][0]["content"]
    assert len(checker.requests) == 1 and result["overall"]


def test_declining_the_findings_ends_the_run_without_a_result(start, tmp_path):
    answer = lambda reason, *_: {"approved": reason == "approve_policy", "comment": "R1 is wrong."}
    result, *_ = start([READ, CHOOSE], report(), approver=answer)
    assert (result["stopped"], result["message"]) == ("findings_declined", "R1 is wrong.")
    assert (result["overall"], result["items"]) == (None, []) and result["by_step"]["check"]["dollars"] > 0
    assert json.loads((tmp_path / "check" / "result.json").read_text())["items"]


def test_a_made_up_quote_is_a_warning_and_changes_no_status(start):
    seen = []

    def person(reason, message, details):
        seen.extend((show_policy if reason == "approve_policy" else show_check)(details))
        return {"approved": True, "comment": ""}

    result, *_ = start([READ, CHOOSE], report("The visit must happen before any tilt test"), approver=person)
    assert [w["source_id"] for w in result["quote_warnings"]] == ["L90001"] and result["items"][0]["status"] == "met"
    text = "\n".join(seen)
    assert "Levitating Footrests" in text and "WARNING" in text and "Date of visit: 2025-01-10" in text


def test_search_limits_stop_the_run_before_the_check(start):
    result, client, checker = start([READ] * 9, steps=3)
    assert "step limit" in result["error"] and len(client.requests) == 3
    assert checker.requests == [] and result["policy_id"] is None and result["dollars"] > 0


def test_a_failed_check_is_a_failed_run_with_no_findings(start):
    result, *_ = start([READ, CHOOSE], report(stop="max_tokens"))
    assert result["error"] == "stopped: max_tokens" and result["items"] == [] and result["by_step"]["check"]["dollars"] > 0
    result, *_ = start([READ, CHOOSE])  # no reply to give, so the call crashes
    assert "cost was not saved" in result["error"] and result["by_step"]["check"]["dollars"] is None
    assert result["dollars"] == result["by_step"]["search"]["dollars"] > 0


def test_a_doubtful_record_opened_in_the_search_stays_flagged(start):
    stranger = document("odd", "LETTER\nPatient: Someone Else")
    look = reply(("read_record", {"record_id": "DocumentReference/odd"}))
    documents = (document("visit", VISIT, "2025-01-10"), stranger)
    result, *_ = start([look, READ, CHOOSE], report(), documents=documents)
    assert [(f["kind"], f["source_id"]) for f in result["flags"]] == [("identity_mismatch", "DocumentReference/odd")]


def test_the_log_can_be_shown_step_by_step(start, tmp_path):
    start([READ, CHOOSE], report())
    text = "\n".join(show(read(tmp_path / "log.jsonl")))
    assert "PERSON asked to approve policy" in text and "CHECK" in text
