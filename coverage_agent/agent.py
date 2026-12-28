"""The agent: a loop that lets the model pick the next tool until a person has approved the findings.

    uv run python -m coverage_agent.agent --chart <chart.json> --out runs/<name>

Each turn: check the limits, send the whole conversation, run the tools the model asked for, send back what
they returned. The conversation only ever grows. Everything that must not go wrong lives in the tools.
"""

import argparse
import hashlib
import json
import time
from pathlib import Path

import anthropic

from . import config, usage
from .approve import ask_in_terminal, headline, report_items
from .chart import Chart
from .cms import CmsClient
from .errors import ToolError
from .index import PolicyIndex
from .policy import PolicyLibrary
from .prompts import GUIDANCE
from .runlog import RunLog
from .schemas import definitions
from .tools import Toolbox, auto_approve

STEPS = """

How to work
You choose each next step, using the tools. Independent tool calls can go in one turn.
1. Read the order: the item, its codes, its date, and anything that affects which policy applies.
2. Find the policy. Search by code and by words, and open the outline of each likely candidate before choosing. If
   none covers this order, or several could and the chart doesn't settle which, stop with ask_person. Don't guess.
3. Read every section that sets rules for this order, and the related documents that add to them.
4. Save each requirement. Put alternatives in separate options, and split each option into conditions that can be
   checked one at a time.
5. Ask for approve_checklist. The checklist then locks, and findings open.
6. For every condition, handoffs included, look for evidence and save a finding. If a search finds nothing, try other
   words and look at what else is in the chart before you save not_found.
7. Ask for approve_findings. Approval ends the run.
If a person declines, act on their comment and ask again."""

NUDGE = "This run is still open. Continue with a tool, or use ask_person to say why you can't."
MAX_NUDGES = 2
MAX_REPLY = 16_000  # tokens in one reply, thinking included
MIN_REPLY = 4_000  # with less than this to spend there is no point in asking


class Halt(Exception):
    """The run can't go on. The message says why."""


class Agent:
    def __init__(self, box: Toolbox, client, settings: dict, log: RunLog, clock=time.monotonic):
        self.box, self.client, self.log, self.clock = box, client, log, clock
        self.model, self.prices, self.limits = settings["model"], settings["prices"], settings["limits"]
        self.steps, self.dollars, self.waited = 0, 0.0, 0.0
        self.tokens = dict.fromkeys(self.prices, 0)
        self.context = 0  # tokens in the conversation so far, counted by the API
        self.started = clock()
        self.tools = definitions()
        # The instructions and tools never change, so they are cached for every turn and every case.
        self.system = [{"type": "text", "text": GUIDANCE + STEPS, "cache_control": {"type": "ephemeral"}}]
        self.messages = [{"role": "user", "content": f"Check the order {box.order_id}, dated {box.order_date}."}]
        self.unsent = len(json.dumps(self.tools)) + len(GUIDANCE + STEPS)  # characters not yet counted by the API
        self.person, box.approver = box.approver, self._ask

    # ---- limits

    def seconds(self) -> float:
        """Working time. A person thinking about an approval doesn't use up the agent's limit."""
        return self.clock() - self.started - self.waited

    def _ask(self, reason: str, message: str, details: dict) -> dict:
        asked = self.clock()
        answer = self.person(reason, message, details)
        self.waited += self.clock() - asked
        self.log.write("approval", reason=reason, message=message, answer=answer)
        return answer

    def _allowance(self) -> int:
        """How long the next reply may be without any chance of passing the cost limit."""
        if self.steps >= self.limits["steps"]:
            raise Halt(f"step limit reached: {self.steps}")
        if self.seconds() >= self.limits["minutes"] * 60:
            raise Halt(f"time limit reached: {self.limits['minutes']} minutes")
        # Assume the worst: nothing is read from the cache, and text runs to a token per 3 characters.
        sending = (self.context + self.unsent / 3) * max(self.prices["input"], self.prices["cache_write"]) / 1e6
        tokens = int((self.limits["dollars"] - self.dollars - sending) * 1e6 / self.prices["output"])
        if tokens < MIN_REPLY:
            raise Halt(f"cost limit reached: ${self.dollars:.2f} spent of ${self.limits['dollars']:.2f}")
        return min(tokens, MAX_REPLY)

    # ---- the loop

    def run(self):
        nudges = 0
        while self.box.status == "running":
            reply = self._think(self._allowance())
            self.messages.append({"role": "assistant", "content": reply.content})
            if reply.stop_reason == "tool_use":
                self._send([self._act(block) for block in reply.content if block.type == "tool_use"])
            elif reply.stop_reason == "end_turn" and nudges < MAX_NUDGES:
                nudges += 1
                self.log.write("nudge", message=NUDGE)
                self._send(NUDGE)
            else:
                # Includes refusals. No other model steps in: that would mix two models in one result.
                raise Halt(f"the model stopped: {reply.stop_reason}")

    def _send(self, content):
        self.messages.append({"role": "user", "content": content})
        self.unsent = len(json.dumps(content))

    def _think(self, max_tokens: int):
        self.steps += 1
        with self.client.messages.stream(
            model=self.model["name"], max_tokens=max_tokens, system=self.system, tools=self.tools, messages=self.messages,
            thinking={"type": "adaptive", "display": "summarized"},  # summaries make the log readable
            output_config={"effort": self.model["effort"]},
            cache_control={"type": "ephemeral"},  # also cache the conversation so far
        ) as stream:
            late = False
            for _ in stream:
                if late := self.seconds() >= self.limits["minutes"] * 60:
                    break
            reply = stream.current_message_snapshot if late else stream.get_final_message()
        counts = usage.tokens(reply.usage)
        self.tokens = {kind: self.tokens[kind] + counts[kind] for kind in counts}
        self.dollars += usage.dollars(counts, self.prices)
        self.context, self.unsent = sum(counts.values()), 0
        self.log.write("model", step=self.steps, stop_reason=reply.stop_reason, tokens=counts,
                       dollars_so_far=round(self.dollars, 4), content=[b.to_dict() for b in reply.content])
        if late:
            raise Halt(f"time limit reached: {self.limits['minutes']} minutes")
        return reply

    def _act(self, block) -> dict:
        try:
            result, failed = self.box.call(block.name, block.input), False
        except ToolError as error:
            result, failed = {"error": str(error)}, True  # the model reads this and tries again
        self.log.write("tool", name=block.name, input=block.input, failed=failed, result=result)
        return {"type": "tool_result", "tool_use_id": block.id, "is_error": failed,
                "content": json.dumps(result, ensure_ascii=False)}


def outcome(agent: Agent, error: str | None) -> dict:
    """The same shape as the simple version's result. Only findings a person approved count as a result."""
    box, done = agent.box, agent.box.status == "finished"
    return {"system": "agent", "model": agent.model["name"], "policy_id": box.case.policy_id,
            "overall": box.case.report()["overall"] if done else None, "items": report_items(box.case) if done else [],
            "flags": box.case.flags, "error": error, "stopped": box.stop_reason, "steps": agent.steps,
            "seconds": round(agent.seconds(), 1), "tokens": agent.tokens, "dollars": round(agent.dollars, 4)}


def run(chart_path: Path, out: Path, approver, client=None, order_id: str | None = None) -> dict:
    settings, log = config.load(), RunLog(out / "log.jsonl")
    index = PolicyIndex(config.DATA_DIR / "policies.db")
    library = PolicyLibrary(CmsClient(config.DATA_DIR / "cms", config.license_accepted()), index)
    box = Toolbox(Chart.load(chart_path), index, library, approver, order_id)
    client = client or anthropic.Anthropic(api_key=config.setting("ANTHROPIC_API_KEY"), timeout=120)
    agent = Agent(box, client, settings, log)
    log.write("start", order=box.order_id, date=str(box.order_date), settings=settings, system=GUIDANCE + STEPS,
              chart_sha256=hashlib.sha256(chart_path.read_bytes()).hexdigest(), person=approver is not auto_approve)
    error = None
    try:
        agent.run()
    except Halt as halt:
        error = str(halt)
    except Exception as crash:  # save what happened before giving up, whatever it was
        error = f"{type(crash).__name__}: {crash}"
    result = outcome(agent, error)
    log.write("end", **{k: result[k] for k in ("error", "stopped", "overall", "steps", "seconds", "dollars")})
    (out / "result.json").write_text(json.dumps(result, indent=1, ensure_ascii=False))
    (out / "case.json").write_text(json.dumps(box.case.snapshot(), indent=1, ensure_ascii=False))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--chart", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--order", help="which order to check, if the chart has several")
    parser.add_argument("--auto-approve", action="store_true", help="for evals: approve without a person, and log that")
    options = parser.parse_args()
    ended = run(options.chart, options.out, auto_approve if options.auto_approve else ask_in_terminal, order_id=options.order)
    waiting = sum(len(item["confirm"]) for item in ended["items"])
    print(f"\n{ended['error'] or ended['stopped'] or headline(ended['overall'], waiting)}: {ended['steps']} steps, "
          f"{ended['seconds']}s, ${ended['dollars']:.3f}. Saved in {options.out}")
