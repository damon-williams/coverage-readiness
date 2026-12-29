"""Run a system on test charts and save every run. The only thing it opens in a test group is charts/.

    uv run python -m evals.run baseline cpap-test-cases --policy L33718 --cases 1 --repeats 1

Each run is a separate process that is given one chart, copied to an empty folder under a neutral name.
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKERS = 4


def one_run(system: str, chart: Path, out: Path, extra: list[str]) -> dict:
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "chart.json"
        shutil.copy(chart, copy)
        command = [sys.executable, "-m", f"coverage_agent.{system}", "--chart", str(copy), "--out", str(out), *extra]
        try:
            done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=1200)
            problem = done.stderr[-2000:] if done.returncode else ""
        except subprocess.TimeoutExpired:
            problem = "no answer after 20 minutes"
    saved = out / "result.json"
    if problem or not saved.exists():
        # A crash is a failed run, saved like any other, not something to quietly retry.
        out.mkdir(parents=True, exist_ok=True)
        saved.write_text(json.dumps({"system": system, "policy_id": None, "overall": None, "items": [], "flags": [],
                                     "error": problem or "no result", "dollars": 0, "seconds": 0}))
    return json.loads(saved.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("system", choices=["baseline", "agent", "combined"])
    parser.add_argument("group", type=Path, help="folder that holds charts/")
    parser.add_argument("--cases", help="comma-separated case numbers; default all")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--policy", help="the right policy, for the simple version only: it can't search")
    options = parser.parse_args()
    if (options.system == "baseline") != bool(options.policy):
        parser.error("--policy is required for the simple version and not allowed for the others")

    charts = sorted((ROOT / options.group / "charts").glob("*.json"))
    if options.cases:
        wanted = {int(n) for n in options.cases.split(",")}
        charts = [c for c in charts if int(c.stem.split("_")[-1]) in wanted]
    extra = ["--policy", options.policy] if options.system == "baseline" else ["--auto-approve"]

    batch = ROOT / "runs" / f"{datetime.now():%Y%m%d-%H%M%S}-{options.system}"
    jobs = [(chart, batch / chart.stem / f"run_{n}") for chart in charts for n in range(1, options.repeats + 1)]

    def go(job):
        outcome = one_run(options.system, *job, extra)
        print(f"{job[0].stem} {job[1].name}: {outcome.get('error') or 'finished'}, "
              f"${outcome['dollars']:.3f}, {outcome['seconds']}s", flush=True)
        return outcome

    # The first run alone fills the prompt cache that the rest then read at a lower price.
    outcomes = [go(jobs[0])]
    with ThreadPoolExecutor(WORKERS) as pool:
        outcomes += pool.map(go, jobs[1:])
    (batch / "batch.json").write_text(json.dumps({"system": options.system, "group": str(options.group),
                                                  "repeats": options.repeats, "cases": [c.stem for c in charts]}))
    print(f"\n{len(jobs)} runs, ${sum(o['dollars'] for o in outcomes):.2f}\nSaved in {batch.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
