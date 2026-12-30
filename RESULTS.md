# Results

**An agent was worth using to find the Medicare policy, but not to check the chart.** Using an agent only for the
search, then one model call for the check, got more overall results right than the full agent, at about a third of the cost.

> Synthetic charts only. AI sessions wrote the cases and the answers, and only AI has checked them against the
> policies. No biller or clinician has. Not for real patients.

## What was compared

All three systems used the same model (Claude Sonnet 5.5, high effort).

- **Full agent:** a loop with tools. It finds the policy, builds a checklist from it and checks the chart.
- **Single call:** one prompt with no tools. It is *given* the right policy, so it skips the search.
- **Combined:** a small agent finds the policy or stops. Then the single call checks the chart.

There were 19 test orders: 16 with a matching policy and 3 where the right answer is to stop and say why. Each system ran three
times on each case it was given. The full agent and the combined version each have two points where a
person approves the work. In these tests, an automatic approver stood in for that person.

## What happened

| | Full agent | Single call | Combined |
| --- | --- | --- | --- |
| Right policy chosen | 48 of 48 | given the policy | 48 of 48 |
| Right overall result: glucose monitors (6 cases) | 18 of 18 | 18 of 18 | 18 of 18 |
| Right overall result: home oxygen (6 cases) | 12 of 18 | 17 of 18 | 16 of 18 |
| Right overall result: one procedure (4 cases) | 12 of 12 | not run | 12 of 12 |
| Stopped properly when no policy could be matched (3 cases) | 9 of 9 | can't be tested | 9 of 9 |
| Crashed runs | 0 of 57 | 0 of 36 | 0 of 57 |

The overall result is one of three: the documentation looks complete, there are gaps, or a person needs to review it.

Cost and time, averaged per run:

| | Full agent | Single call | Combined |
| --- | --- | --- | --- |
| Glucose and oxygen only (all three ran these) | $0.35, 112 s | $0.08, 41 s | $0.11, 49 s |
| All 19 cases | $0.27, 88 s | not run | $0.09, 40 s |

## What I learned

- **Use an agent where the path is unknown.** Finding the policy takes a varying number of searches, and sometimes the right move is
  to stop and ask. Checking a chart against a known policy is the same job every time, and one call did it well.
- **If you already know the policy, the single call is enough.** It was the cheapest, and as accurate as the combined
  version: they differ by one run, on one chart.
- **The mistakes were on the cautious side.** No system called a chart complete when the answer key said otherwise. Eight of the nine
  wrong results were false alarms on complete oxygen charts: an optional "when applicable" note was treated as a
  gap. In the ninth, the full agent asked for human review where the answer was "gaps found". I left this unfixed rather
  than tune the prompts to the test.

## Limits

- This is a small test: 19 short, tidy, synthetic charts. Real charts are longer and messier.
- I designed the combined version after seeing how the other two scored on these same cases, so this isn't a fresh test of
  it. Its code and prompts didn't change between its three runs.
- The oxygen answer key and checklist were corrected after the first runs were scored: one more answer was accepted for one item, and two
  missing policy passages were added. No number on this page changed as a result.
- Scores for individual checklist items aren't compared here, because the scorer undercounts a system that groups several rules
  into one requirement. The full reports in [`results/`](results/) include them.
- The project owner passed all 18 no-policy runs on the AI examiner's recommendation, and isn't a billing expert.
- An earlier set of CPAP cases is left out because it was run on an older version of the agent.

## What I'd do next

Have a biller check the cases, test new cases that no system has seen, try long and messy charts, and fix how the scorer handles grouped
requirements.

<details>
<summary>Where the numbers come from</summary>

| Group | Full agent | Single call | Combined |
| --- | --- | --- | --- |
| Glucose | `20261228-155739-agent` | `20261228-162509-baseline` | `20261228-201456-combined`, `20261228-214510-combined` |
| Oxygen | `20261228-160749-agent-corrected-key` | `20261228-162834-baseline-corrected-key` | `20261228-201712-combined-corrected-key`, `20261228-214821-combined` |
| Procedure | `20261228-161924-agent` | not run | `20261228-201957-combined`, `20261228-215205-combined` |
| No matching policy | `20261228-162412-agent` | not run | `20261228-202115-combined`, `20261228-215402-combined` |

This page counts every run ("the system's own overall result" in the reports). The reports grade each case on its worst run, so their
totals look different.

</details>
