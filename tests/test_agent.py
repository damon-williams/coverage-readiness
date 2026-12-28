"""The loop, driven by scripted replies instead of a model."""

import json
from types import SimpleNamespace

import pytest
from anthropic.types import Message

from coverage_agent.agent import Agent, Halt, outcome
from coverage_agent.approve import show_checklist, show_findings
from coverage_agent.replay import differences, show
from coverage_agent.runlog import RunLog, read
from coverage_agent.schemas import definitions
from coverage_agent.tools import auto_approve

SETTINGS = {"model": {"name": "test", "effort": "high"}, "limits": {"steps": 20, "minutes": 10, "dollars": 1.0},
            "prices": {"input": 2.0, "cache_write": 2.5, "cache_read": 0.1, "output": 10.0}}


def reply(*calls, stop=None, output=100):
    content = [{"type": "tool_use", "id": f"t{i}", "name": n, "input": a} for i, (n, a) in enumerate(calls)]
    return Message.model_validate({
        "id": "m", "type": "message", "role": "assistant", "model": "test", "stop_sequence": None,
        "content": content or [{"type": "text", "text": "Done."}], "stop_reason": stop or ("tool_use" if calls else "end_turn"),
        "usage": {"input_tokens": 1000, "output_tokens": output, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0}})


class FakeClient:
    def __init__(self, replies, on_event=lambda: None):
        self.replies, self.on_event, self.requests = list(replies), on_event, []
        self.messages = self

    def stream(self, **request):
        self.requests.append({**request, "messages": list(request["messages"])})
        self.current_message_snapshot = self.replies.pop(0)
        return self

    def __enter__(self): return self
    def __exit__(self, *_): return False
    def get_final_message(self): return self.current_message_snapshot

    def __iter__(self):
        self.on_event()
        yield SimpleNamespace()


def ask(reason, policy_id=None):
    return "ask_person", {"reason": reason, "message": "Please check.", "policy_id": policy_id}


def save(kind, value):
    return "save", {"requirement": None, "finding": None, "flag": None, kind: value}


FULL = [
    reply(("read_policy", {"policy_id": "L90001", "section": None})),
    reply(save("requirement", {
        "replaces": None, "title": "Visit before test", "responsible": "ordering_practice", "due": "by_order",
        "policy_quotes": [{"policy_id": "L90001", "quote": "The in-person visit takes place before the tilt test"}],
        "options": [{"label": "Visit first", "conditions": [{"text": "Visit is before test", "needs_comparison": True, "confirm_with": None}]}]})),
    reply(ask("approve_checklist", "L90001")),
    reply(("compare", {"check": "date_before", "limits": [], "unit": None, "values": [
        {"source_id": "DocumentReference/visit", "quote": "Date of visit: 2025-01-10", "value": "2025-01-10"},
        {"source_id": "DocumentReference/test", "quote": "Date of test: January 20, 2025", "value": "2025-01-20"}]})),
    reply(save("finding", {"condition_id": "R1.a.1", "status": "met", "explanation": "The visit came first.",
                           "comparison_ids": ["C1"], "evidence": [
                               {"record_id": "DocumentReference/visit", "quote": "Date of visit: 2025-01-10"}]})),
    reply(ask("approve_findings")),
]


@pytest.fixture
def start(make_box, tmp_path):
    def make(replies, approver=auto_approve, limits=None, **options):
        client = FakeClient(replies, options.pop("on_event", lambda: None))
        settings = {**SETTINGS, "limits": {**SETTINGS["limits"], **(limits or {})}}
        agent = Agent(make_box(approver=approver), client, settings, RunLog(tmp_path / "log.jsonl"), **options)
        return agent, client, tmp_path / "log.jsonl"
    return make


def test_a_full_run_ends_with_an_approved_result(start):
    agent, client, log = start(FULL)
    agent.run()
    result = outcome(agent, None)
    assert (result["overall"], result["policy_id"], result["steps"]) == ("documentation_looks_complete", "L90001", 6)
    item = result["items"][0]
    assert item["status"] == "met" and item["evidence"][0]["record_id"] == "DocumentReference/visit"
    # Auto-approval is on the record, and says nobody looked.
    approvals = [e for e in read(log) if e["event"] == "approval"]
    assert len(approvals) == 2 and all("No person" in e["answer"]["comment"] for e in approvals)


def test_the_conversation_only_grows(start):
    agent, client, _ = start(FULL)
    agent.run()
    for before, after in zip(client.requests, client.requests[1:]):
        assert after["messages"][:len(before["messages"])] == before["messages"]
        assert (after["system"], after["tools"]) == (before["system"], before["tools"])


def test_a_refused_tool_call_goes_back_to_the_model_with_the_reason(start):
    agent, client, _ = start([reply(("read_record", {"record_id": "nope"})), *FULL])
    agent.run()
    sent = client.requests[1]["messages"][-1]["content"][0]
    assert sent["is_error"] and "nope" in json.loads(sent["content"])["error"]


def test_a_person_can_decline_and_the_agent_must_ask_again(start):
    answers = iter([{"approved": False, "comment": "Split it."}, {"approved": True, "comment": ""}, {"approved": True, "comment": ""}])
    agent, client, _ = start([*FULL[:3], *FULL[2:]], approver=lambda *_: next(answers))
    agent.run()
    assert "Split it." in client.requests[3]["messages"][-1]["content"][0]["content"]
    assert agent.box.status == "finished"


def test_stopping_for_a_person_is_a_result_without_findings(start):
    agent, *_ = start([reply(ask("no_policy_fits"))])
    agent.run()
    result = outcome(agent, None)
    assert (result["stopped"], result["overall"], result["items"]) == ("no_policy_fits", None, [])


def test_step_limit(start):
    look = reply(("search_chart", {"words": None, "record_type": None, "date_from": None, "date_to": None}))
    agent, client, _ = start([look] * 9, limits={"steps": 3})
    with pytest.raises(Halt, match="step limit"):
        agent.run()
    assert len(client.requests) == 3


def test_cost_limit_can_never_be_passed(start):
    look = lambda: reply(("read_record", {"record_id": "nope"}), output=15_000)
    agent, client, _ = start([look() for _ in range(9)], limits={"dollars": 0.5})
    with pytest.raises(Halt, match="cost limit"):
        agent.run()
    assert agent.dollars <= 0.5
    # Replies are kept short enough that even the longest one allowed would fit.
    assert client.requests[-1]["max_tokens"] < client.requests[0]["max_tokens"]


def test_time_limit_cuts_off_a_long_reply_but_not_a_slow_person(start):
    now = [0.0]

    def slow(*_):
        now[0] += 3600
        return {"approved": True, "comment": ""}

    agent, *_ = start(FULL, approver=slow, clock=lambda: now[0])
    agent.run()
    assert agent.box.status == "finished" and agent.seconds() == 0

    def later():
        now[0] += 700

    agent, *_ = start(FULL, on_event=later, clock=lambda: now[0])
    with pytest.raises(Halt, match="time limit"):
        agent.run()
    assert agent.dollars > 0


def test_a_silent_model_is_nudged_twice_and_a_refusal_ends_the_run(start):
    agent, client, _ = start([reply(), reply(), reply()])
    with pytest.raises(Halt, match="end_turn"):
        agent.run()
    assert len(client.requests) == 3
    agent, client, _ = start([reply(stop="refusal")])
    with pytest.raises(Halt, match="refusal"):
        agent.run()


def test_replay_gives_the_same_results_and_notices_a_change(start, make_box):
    agent, _, log = start(FULL)
    agent.run()
    events = read(log)
    assert differences(events, make_box()) == []
    altered = [e for e in read(log)]
    next(e for e in altered if e["event"] == "tool" and e["name"] == "compare")["result"]["result"] = "false"
    assert differences(altered, make_box()) == ["tool call 4, compare"]
    assert any("PERSON asked to approve checklist" in line for line in show(read(log)))


def test_approval_screens_show_quotes_and_evidence(start):
    seen = []

    def person(reason, message, details):
        seen.extend((show_checklist if reason == "approve_checklist" else show_findings)(details))
        return {"approved": True, "comment": ""}

    agent, *_ = start(FULL, approver=person)
    agent.run()
    text = "\n".join(seen)
    assert "takes place before the tilt test" in text and "2025-01-10 and 2025-01-20 is true" in text


def test_tool_schemas_are_strict_and_keep_every_field():
    tools = {t["name"]: t for t in definitions()}
    assert len(tools) == 7 and all(t["strict"] for t in tools.values())
    assert "$ref" not in json.dumps(tools)
    requirement = tools["save"]["input_schema"]["properties"]["requirement"]["anyOf"][0]
    assert set(requirement["required"]) == {"replaces", "title", "policy_quotes", "responsible", "due", "options"}
    assert requirement["properties"]["title"]["type"] == "string"
