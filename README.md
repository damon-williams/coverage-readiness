# Coverage-readiness agent

A portfolio demo by Greenwork Consulting. Given a **synthetic** patient chart and an ordered service, it finds
the Medicare policy, builds a checklist from it, checks the chart and shows what's missing. Not for real patients.
See [spec.md](spec.md) for the design and [BUILD_LOG.md](BUILD_LOG.md) for how it was built.

```bash
uv sync
uv run python -m coverage_agent.index   # build the local policy index in data/
uv run pytest -m "not live and not paid"   # offline tests
uv run pytest -m live                   # tests on real open data
```

Check one chart. You approve the checklist and the findings in the terminal:

```bash
uv run python -m coverage_agent.agent --chart cpap-test-cases/charts/case_01.json --out runs/try-1
uv run python -m coverage_agent.replay runs/try-1/log.jsonl   # what it did, step by step
```

Or use the cheaper combined version: a small agent finds the policy, then one call checks the chart. You approve the
policy and the findings:

```bash
uv run python -m coverage_agent.combined --chart cpap-test-cases/charts/case_01.json --out runs/try-2
```
