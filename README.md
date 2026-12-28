# Coverage-readiness agent

A portfolio demo by Greenwork Consulting. Given a **synthetic** patient chart and an ordered service, it finds
the Medicare policy, builds a checklist from it, checks the chart and shows what's missing. Not for real patients.
See [spec.md](spec.md) for the design and [BUILD_LOG.md](BUILD_LOG.md) for how it was built.

```bash
uv sync
uv run python -m coverage_agent.index   # build the local policy index in data/
uv run pytest -m "not live"             # offline tests
uv run pytest -m live                   # tests on real open data
```
