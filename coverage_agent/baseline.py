"""The simple version: one prompt, no tools. This is the score the agent has to beat.

It is handed the right policy, every document that policy links to, and the whole chart. The agent has to
find all of that itself, so this comparison leans in the simple version's favor.
"""

import argparse
import json
import time
from pathlib import Path
from typing import Literal

import anthropic
from pydantic import Field

from . import config, rules, usage
from .chart import Chart
from .cms import CmsClient
from .errors import ToolError
from .index import PolicyIndex
from .policy import PolicyLibrary
from .prompts import GUIDANCE
from .schemas import CONFIRM_WITH, ChartQuote, Flag, PolicyQuote, Strict, TextOrEmpty

MAX_TOKENS = 32000


class CheckedRequirement(Strict):
    title: str
    policy_quotes: list[PolicyQuote]
    responsible: Literal["ordering_practice", "supplier", "other"]
    due: Literal["by_order", "after_order"]
    status: Literal["met", "not_met", "not_found", "needs_human_review"]
    explanation: str
    evidence: list[ChartQuote]
    confirm_with: TextOrEmpty = Field(description=CONFIRM_WITH)


class Report(Strict):
    requirements: list[CheckedRequirement]
    overall: Literal["documentation_looks_complete", "gaps_found", "needs_human_review"]
    flags: list[Flag]


def policy_blocks(library: PolicyLibrary, policy_id: str, on) -> list[str]:
    main = library.open(policy_id, on)
    documents = [main]
    for link in main.related:
        try:
            documents.append(library.open(link["policy_id"], on))
        except ToolError:
            pass  # not in effect on the order date
    return [json.dumps({"policy_id": d.id, "title": d.title, "version": d.version,
                        **({"notes": d.notes} if d.notes else {}), "untrusted_text": d.text},
                       ensure_ascii=False) for d in documents]


def request(chart: Chart, library: PolicyLibrary, policy_id: str, order_id: str, on) -> dict:
    """Policy first and chart last, so the long policy text is cached and shared between cases."""
    settings = config.load()["model"]
    policy = "Policy documents, main policy first:\n" + "\n".join(policy_blocks(library, policy_id, on))
    records = "\n".join(json.dumps({"record_id": r.id, "title": r.title, "untrusted_text": r.text}, ensure_ascii=False)
                        for r in chart.records.values())
    task = f"Chart records:\n{records}\n\nThe order to check is {order_id}, dated {on}."
    return {
        "model": settings["name"], "max_tokens": MAX_TOKENS, "system": GUIDANCE,
        "output_config": {"effort": settings["effort"],
                          "format": {"type": "json_schema", "schema": Report.model_json_schema()}},
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": policy, "cache_control": {"type": "ephemeral"}},
            {"type": "text", "text": task}]}],
    }


def result(report: Report, policy_id: str) -> dict:
    items = []
    for i, r in enumerate(report.requirements, 1):
        handoff = rules.is_handoff(r.responsible, r.due, bool(r.confirm_with))
        waiting = not handoff and rules.counted(r.status, r.confirm_with) == rules.CONFIRM
        items.append({"id": f"R{i}", **r.model_dump(exclude={"confirm_with"}), "handoff": handoff,
                      "confirm": [{"text": r.title, "with": r.confirm_with}] if waiting else []})
    return {"policy_id": policy_id, "overall": report.overall, "items": items,
            "flags": [f.model_dump() for f in report.flags]}


def run(chart_path: Path, policy_id: str, out: Path):
    chart = Chart.load(chart_path)
    order_id, on = chart.order()
    library = PolicyLibrary(CmsClient(config.DATA_DIR / "cms", config.license_accepted()),
                            PolicyIndex(config.DATA_DIR / "policies.db"))
    body = request(chart, library, policy_id, order_id, on)
    client = anthropic.Anthropic(api_key=config.setting("ANTHROPIC_API_KEY"))
    started = time.monotonic()
    with client.messages.stream(**body) as stream:
        reply = stream.get_final_message()
    counts = usage.tokens(reply.usage)
    # No fallback to another model: a refusal or cut-off answer counts as a failed run.
    finished = reply.stop_reason == "end_turn"
    text = next((b.text for b in reversed(reply.content) if b.type == "text"), "")
    outcome = result(Report.model_validate_json(text), policy_id) if finished else {
        "policy_id": policy_id, "overall": None, "items": [], "flags": [], "error": f"stopped: {reply.stop_reason}"}
    outcome |= {"system": "baseline", "model": reply.model, "seconds": round(time.monotonic() - started, 1),
                "tokens": counts, "dollars": round(usage.dollars(counts, config.load()["prices"]), 4)}
    out.mkdir(parents=True, exist_ok=True)
    (out / "result.json").write_text(json.dumps(outcome, indent=1, ensure_ascii=False))
    (out / "log.json").write_text(json.dumps({"request": body, "reply": reply.to_dict()}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chart", type=Path, required=True)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--out", type=Path, required=True)
    options = parser.parse_args()
    run(options.chart, options.policy, options.out)
