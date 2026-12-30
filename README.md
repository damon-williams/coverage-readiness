# Coverage-readiness agent

A portfolio demo by Greenwork Consulting. Given a patient chart and an ordered service, it finds the Medicare policy
that applies, checks the chart against it and shows what's missing.

> **Not for real patients.** Every chart here is synthetic. Only AI has checked the test cases and answers against the
> policies. No biller or clinician has.

## What I found

**An agent was worth using to find the policy, but not to check the chart.** The combined version, which uses an agent only
for the search, got 46 of 48 overall results right, against 42 of 48 for the full agent. It cost about a third as much:
$0.09 against $0.27 per run.

A single call that was handed the right policy did about as well on the two groups it ran (35 of 36, against 34 of 36 for
combined) and cost less. But it can't find the policy itself.

See [RESULTS.md](RESULTS.md) for the full comparison and its limits.

## How it works

1. **Find the policy.** A small agent reads the order and searches a local index of Medicare policies. If it can't match
   one, it stops and says why.
2. **You approve the policy.** If you decline, your comment goes back to the agent.
3. **Check the chart.** One model call lists what the policy requires and what the chart shows for each requirement, with
   quotes from both. Code then warns you about any quote it can't find in its source.
4. **You approve the findings.** If you decline, the run ends without a result.

In the tests, an automatic approver stood in for the person at both stops.

## Set it up

You need [uv](https://docs.astral.sh/uv/) and an Anthropic API key. Copy `.env.example` to `.env` and add your key. To open
local Medicare policies, which the example below needs, read the license terms described in that file and set
`CMS_LICENSE_ACCEPTED=yes` if you agree. Then:

```bash
uv sync
uv run python -m coverage_agent.index   # build the policy index in data/
```

## Run it

This calls the model, so it costs money. Use a new `--out` folder for each run.

```bash
uv run python -m coverage_agent.combined --chart cpap-test-cases/charts/case_01.json --out runs/my-run
```

See what the search agent did, step by step (free):

```bash
uv run python -m coverage_agent.replay runs/my-run/log.jsonl
```

## The first version

The full agent is kept for comparison. It does the whole job in one loop, and you approve the checklist and then the findings:

```bash
uv run python -m coverage_agent.agent --chart cpap-test-cases/charts/case_01.json --out runs/my-agent-run
```

## Tests

These are free. The second set needs the policy index and internet access.

```bash
uv run pytest -m "not live and not paid"
uv run pytest -m live
```

## More

- [RESULTS.md](RESULTS.md): scores, costs and limits
- [BUILD_LOG.md](BUILD_LOG.md): what was tried, what failed and what changed
- [spec.md](spec.md): the original design, written for the full agent
