"""Show a saved run step by step, or prove its tool results by running them again without a model.

    uv run python -m coverage_agent.replay runs/<name>/log.jsonl
    uv run python -m coverage_agent.replay runs/<name>/log.jsonl --chart <chart.json>
"""

import argparse
import hashlib
import json
from pathlib import Path

from . import config
from .chart import Chart
from .cms import CmsClient
from .errors import ToolError
from .index import PolicyIndex
from .policy import PolicyLibrary
from .runlog import read
from .tools import Toolbox


def show(events: list[dict], width: int = 300) -> list[str]:
    def short(value) -> str:
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
        return text if len(text) <= width else text[:width] + f"… ({len(text)} characters)"

    lines = []
    for e in events:
        at = f"[{e['at']:>6.1f}s]"
        if e["event"] == "start":
            lines.append(f"{at} START {e['order']} dated {e['date']}, model {e['settings']['model']['name']}")
        elif e["event"] == "model":
            lines.append(f"{at} STEP {e['step']}, ${e['dollars_so_far']:.3f} so far")
            for block in e["content"]:
                said = block.get("thinking") or block.get("text")
                lines += [f"          thinks: {short(said)}"] if said else []
        elif e["event"] == "tool":
            asked = {k: v for k, v in e["input"].items() if v is not None}
            lines += [f"          {e['name']} {short(asked)}", f"            {'REFUSED' if e['failed'] else 'returned'}: {short(e['result'])}"]
        elif e["event"] == "approval":
            lines.append(f"          PERSON asked to {e['reason'].replace('_', ' ')}: {short(e['answer'])}")
        else:
            lines.append(f"{at} {e['event'].upper()} {short({k: v for k, v in e.items() if k not in ('event', 'at')})}")
    return lines


def differences(events: list[dict], box: Toolbox) -> list[str]:
    """Make the same tool calls again, giving the answers the person gave, and list what comes back different."""
    answers = [e["answer"] for e in events if e["event"] == "approval"]
    box.approver = lambda *_: answers.pop(0)
    found = []
    for number, e in enumerate((e for e in events if e["event"] == "tool"), 1):
        try:
            result = box.call(e["name"], e["input"])
        except ToolError as error:
            result = {"error": str(error)}
        if json.loads(json.dumps(result)) != e["result"]:
            found.append(f"tool call {number}, {e['name']}")
    return found


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("log", type=Path)
    parser.add_argument("--chart", type=Path, help="the chart this run used, to run its tool calls again")
    options = parser.parse_args()
    events = read(options.log)
    if options.chart:
        start = events[0]
        if hashlib.sha256(options.chart.read_bytes()).hexdigest() != start["chart_sha256"]:
            raise SystemExit("That is not the chart this run used.")
        index = PolicyIndex(config.DATA_DIR / "policies.db")
        library = PolicyLibrary(CmsClient(config.DATA_DIR / "cms", config.license_accepted()), index)
        changed = differences(events, Toolbox(Chart.load(options.chart), index, library, None, start["order"]))
        print("Different this time: " + "; ".join(changed) if changed else
              f"All {sum(e['event'] == 'tool' for e in events)} tool calls gave the same results again.")
    else:
        print("\n".join(show(events)))
