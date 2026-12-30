# Build log

What we tried, what failed and what we changed, step by step. Source material for the case study.

## Step 1: policy index and tools (2026-12-27)

**Goal.** The policy search and all seven tools, tested without a model, so that later failures can be
blamed on the model or the prompt rather than on the plumbing.

### Built

- A local index of 3,379 Medicare policies (345 national, 935 local, 2,099 articles) and the states where
  each local policy applies.
- A policy reader that opens the version in effect on the order date.
- A chart reader, a quote checker, a comparison tool, a case file with the guardrails, and the seven tools.
- 80 tests at the end of this part: 61 offline ones on an invented service with invented rules, and 19 on real open data.

### Design choices

| Choice | Why |
| --- | --- |
| Code picks the policy version | It is a date comparison, not a judgment |
| Requirements are options made of small conditions | "Either X, or Y plus a symptom" is common in policies. Code combines the results, so one failed option can't be reported as a failure while another is still open |
| Values are quoted from the chart, limits from the policy | The model can't supply a number that isn't written down |
| "Borderline" is a possible answer | If rounding a value to the policy's precision would flip the result, a person decides |
| Every document is checked for the patient's name, birth date and ID | A record filed in the chart can still belong to someone else |
| "Not found" lists the searches run and records opened | The list comes from the run itself, not from the model's account |
| Supplier tasks and later tasks are handoffs, not gaps | The practice can't complete them when it places the order |
| Policy and chart text is returned in fields named `untrusted_...` | Keeps data visibly separate from instructions. The real protection is that the rules are in code |

### What failed, and what we changed

1. **The index build crashed on duplicate ids.** CMS lists a future version beside the current one, and
   version numbers have gaps. We index the newest and walk back to the one in effect on the order date.
2. **Searching "continuous glucose monitor" missed the equipment policy.** Regional contractors each publish
   a copy of the same policy, and one title filled the page. We now group identical titles into one result.
   A longer list would only have hidden the problem.
3. **The index build took 85 seconds.** It made about 60 requests one after another. It now makes six at a time and takes 26.

### Known limits

- Without the license step below, the index has no billing codes and local policies can't be opened.
- A document that leaves out the patient's ID goes to a person, even if it is theirs. That is cautious on
  purpose, but on real charts it could send too many records to review.
- The model decides whether a condition needs a comparison and whether a task belongs to the supplier. A
  wrong answer to either could hide a gap. The person approving the checklist sees both.
- Attachments other than plain text or HTML can't be read. The record says so.

### Fairness note

The spec lists the expected result of all 11 CPAP cases, and it was read before the build. The answer key's
field names and list lengths were also seen, but not its values. The review copy and the build and check
scripts were not opened. So the CPAP cases measure progress during development. They are not a blind test;
the hidden service is.

## Step 1b: local policies (2026-12-27)

**Goal.** Open the local policies, which need a CMS license token.

**Decision.** CMS treats requesting a token as accepting the AMA (CPT), ADA (CDT) and AHA (UB-04) terms.
Damon reviewed a summary with a link to the full terms and accepted. The code never requests a token unless
`CMS_LICENSE_ACCEPTED=yes` is set, so anyone who clones the repo makes their own decision.

### Design choices

| Choice | Why |
| --- | --- |
| Keep only the billing codes CMS maintains (HCPCS Level II) | The project doesn't need CPT, CDT or UB-04 codes. They are dropped before anything is saved, cache included |
| Token held in memory only | It lasts an hour and is easy to request again |
| Use the wording published by the order date | See below |

### What failed, and what we changed

1. **"In effect on the order date" was not enough.** CMS edited the general documentation article (A55426) at
   least three times after the March 2026 order dates without changing its 2024 effective date. A May 2025 edit
   even reversed which document wins when two disagree. Choosing by effective date alone would have shown the
   agent wording nobody had seen when the order was written. The reader now takes the newest edit published by
   the order date, and says when later edits exist.
2. **One article links to about 100 policies.** Listing them all would swamp the reply, so it shows 20 and says
   how many it left out.

### Known limits

- Services billed only with CPT codes, such as most procedures, can be found by words but not by code.
- Policy wording can still mention a CPT code. None of the five documents we checked did. Policy text stays out
  of git either way.
- If CMS edited a document after the order date and no earlier wording exists, the reader uses the later
  wording and adds a note.

## Decision: model (2026-12-27)

Damon asked for an older, cheaper model than Claude Opus 5.6. We chose Claude Sonnet 5.5: half the price per
token, one generation older, and not due to retire before September 2027. Haiku 4.5 is cheaper still but is past its
earliest retirement date, so a published demo could stop working. The per-run limit dropped from $2 to $1.
The model is one line in `config.toml`, and both versions read it, so the comparison stays fair.

## Step 2: the simple version (2026-12-27, not scored yet)

**Goal.** A single-prompt version to measure the agent against, and a grader both will share.

### Built

- `coverage_agent/baseline.py`: one prompt, no tools. It is handed the right policy, every document that policy links
  to, and the whole chart.
- `coverage_agent/prompts.py`: the guidance both versions get, word for word.
- `evals/run.py` runs each case in its own process with one chart in an empty folder. `evals/score.py` is the only
  code that opens the answer key.
- A draft reference checklist linking answer-key items A to D to policy passages. A separate agent wrote it, so the
  session building the agent never read the key.

### Design choices

| Choice | Why |
| --- | --- |
| The simple version is told the right policy | It can't search. This favors it, so a win for the agent means more |
| It works out its own overall result | That is what a first attempt would really look like. The agent gets this from code |
| Items are matched by policy passage, not by title | Wording varies; the passage doesn't. A requirement matches one item at most, so quoting everything earns nothing |
| Real rules outside the key are "extras", not errors | The key has four items; the policy has more. A person judges them |
| A refusal or cut-off answer is a failed run | Quietly switching to another model would mix two models in one score |
| The grader refuses to run until the reference is approved | Grading against an unchecked draft would produce numbers nobody should trust |

### What failed, and what we changed

1. **A linked article would not open.** CMS leaves the effective date blank on some background articles. The reader now
   uses the publication date for those.
2. **The drafting agent advised holding the scores.** It raised 8 questions about the answer key for Damon to decide.
   Grading is paused until then.

### Measured

One run on case 1: $0.16 and 33 seconds. With the policy text already cached, the same run would cost about $0.06.

## Step 2, continued: reference approved, scores on hold (2026-12-27)

Damon approved the reference checklist and answer key in a separate session, on the AI reviewer's recommendation. This
session was told only that they were approved. It does not open the test-case folder, apart from the charts, and does not touch the grader, which is being
updated separately.

- The eval runner used to read the policy id from the reference checklist. It now gets it on the command line, so the
  only thing it opens is the charts folder. A test enforces this.
- The simple version ran on all 11 cases, 3 times each. The runs are saved and have not been graded.

## Step 3: the agent (2026-12-27, not scored yet)

### Built

- `agent.py`: the loop. Check the limits, send the conversation, run the tools the model asked for, send back what they
  returned, repeat until a person approves the findings.
- `approve.py`: the two approval screens. With `--auto-approve`, the log says no person reviewed the run.
- `runlog.py` and `replay.py`: every action is one line in a log. Replay shows a run step by step, or repeats its tool
  calls without a model and reports anything that comes back different.

### Design choices

| Choice | Why |
| --- | --- |
| No agent framework | The loop is short enough to read, and every decision in it can be explained |
| The conversation only grows | Editing it would confuse the model, break its saved reasoning and lose the cache discount |
| Limits are checked before each call | Each reply is capped so that even the longest one allowed can't pass the cost limit |
| Waiting for a person doesn't use up the time limit | Otherwise a careful review would end the run |
| A refused tool call goes back with the reason | The model can fix its own mistake, and the rule still holds |
| An unfinished run has no result | Findings nobody approved are not findings |

### What failed, and what we changed

1. **The API rejected the seven tools.** Their strict rules were too large together, though each worked alone. No offline
   test could have caught it. Writing shared parts in place and dropping automatic labels fixed it, and all seven are
   still strict.

### First real run (case 1, not graded)

18 steps, 95 seconds, $0.32. The simple version averages about $0.07 and 33 seconds. All 64 tool calls gave the same
results when replayed. Code refused 9 calls, and the model corrected each one.

Seen but **not changed**, because failures are reviewed before any fix:

- **A real rule outside the four test items changed the overall result.** The policy says the sleep test must use an
  FDA-approved device and come from a qualified provider. The chart says neither, so the agent reported gaps. The spec
  expects this case to look complete. Damon decides how such rules should count.
- **It saved the same requirement twice** and had no way to delete the copy.

## Scores for the simple version, and the agent's full set (2026-12-28)

Damon scored the simple version and shared only the totals. The agent was not changed after hearing them.

Simple version, 11 cases, 3 runs each, worst run counts: requirements found 44/44, findings correct 42/44, false "met" 0,
overall result 11/11, flags 11/11, invented requirements 0. About $0.07 and 32 seconds a run.

The agent then ran on the same cases, with the same code as its first real run (commit 1ce8f9e):

| | Simple version | Agent |
| --- | --- | --- |
| Runs finished | 33 of 33 | 33 of 33 |
| Cost per run | about $0.07 | $0.28 on average, $0.33 at most |
| Time per run | about 32 seconds | 87 seconds on average, 105 at most |
| Total cost | $2.17 | $9.33 |

The agent took 15.6 steps on average. Code refused 186 of its 2,036 tool calls. The most common reasons:

- 128: it tried to save "not found" before searching the chart.
- 31: a quote was under four words.
- 17: it gave a date check the wrong number of dates.

Not scored yet. The comparison is not quite equal: the simple version is given the right policy, and the agent finds it.

### Scores for both versions (2026-12-28)

Damon ran the scorer and shared the totals. 11 cases, 3 runs each, worst run counts.

| | Simple version | Agent |
| --- | --- | --- |
| Right policy | given to it | 11/11 |
| Requirements found | 44/44 | 44/44 |
| Findings correct | 42/44 | 43/44 |
| False "met" | 0 | 0 |
| Graded overall result | 11/11 | 11/11 |
| Flags | 11/11 | 11/11 |
| Invented requirements | 0 | 0 |
| Cost and time per run | $0.07, 32 s | $0.28, 87 s |

One finding out of 44 is too small a difference to call a win. On these cases the agent matches the simple version at four
times the cost. It did find the policy itself.

**The graded overall result is not what a user sees.** We counted the overall results the runs themselves reported, without
the answer key:

| Reported to the user | Simple version | Agent |
| --- | --- | --- |
| Looks complete | 4 of 33 | 0 of 33 |
| Gaps found | 20 | 23 |
| Needs human review | 9 | 10 |
| Cases whose three runs disagreed | 3 | 1 |

The agent never told anyone a chart looks complete. In case 1, which the spec expects to look complete, all three agent runs
and two of three simple runs reported gaps. The cause there is the rule noted earlier: an FDA-approved sleep test device and
a qualified test provider, which the chart doesn't mention. Not fixed yet. How such rules should count is Damon's decision.

## Step 3, continued: a "confirm with others" list (2026-12-28, not run on the cases yet)

**The problem.** Neither version could reliably call a clean chart complete. The agent marked one policy rule, about the test
device's approval and the lab's Medicare status, "not found" in 30 of 33 runs. A clinic's chart rarely says either.

**The decision (Damon's).** List such facts for follow-up, but don't count them as gaps. A condition belongs on the list only if:

1. It is a fact about another organization or its equipment, never about the patient or what the practice did.
2. The policy doesn't say the practice's own records must show it.
3. The chart says nothing about it. If the chart shows it is false, or conflicts, it counts as before.

**How real gaps stay visible.**

- The agent labels conditions while building the checklist, before it looks for evidence. Approval locks the labels.
- Code applies rule 3 and works out the overall result. In the simple version the model still writes its own overall result.
- The label sits on one condition, so a gap beside it in the same requirement still counts.
- An unconfirmed item is never shown as "met", and the number of items to confirm is shown with the overall result.

**What this can't do.** Code can't tell whether a label fits rules 1 and 2. A person checks that when approving the checklist,
and in evals nobody does. The simple version labels and answers in one go, so nothing forces it to decide the label first.

**Fairness.** Both versions get the same definition. These 11 cases led to the change, so a better result on them is not proof
that it works in general. The oxygen, glucose monitor and no-policy cases will be the first fair test.

Runs saved before this change can still be shown step by step. Re-executing one with `--chart` needs commit ea29b14.

### Trying it on case 1 (2026-12-28)

**What failed, and what we changed**

1. **The API rejected the tools again as too large.** The seven tools already sat at its limit, and even one yes/no field
   went over. Four optional text fields now use empty text instead of null. All seven tools are still strict. A new test
   (`uv run pytest -m paid`, about one cent) checks this with the real API, since no free test can.
2. **An older rule hid the new list.** Both versions labelled the outside facts correctly, but also marked them as someone
   else's job. The handoff rule then left them out completely, even if the chart had shown them to be false. The first runs
   said "looks complete" with nothing to confirm, which looked like success. Code now treats a labelled fact due by the
   order date as something to confirm, whoever is responsible for it.

**Result.** We rechecked the two saved runs under the corrected rule, without calling the model again:

- Agent: documentation looks complete, 3 items to confirm with others. $0.34, 104 seconds, 18 steps.
- Simple version: documentation looks complete, 2 items to confirm with others. $0.16 (nothing cached yet), 35 seconds.

This is one run each on one case, and that case led to the change. It shows the feature works, not how reliable it is.

## Testing beyond CPAP: the plan (2026-12-28)

**The problem.** The agent's code has no CPAP words, codes or rules, but every scored case was CPAP. Good scores there don't
show that it works for other orders, and we were tuning against the same 11 cases.

**The decision (Damon's).** Stop tuning on CPAP and test a broad mix: glucose monitor, home oxygen, a scan or procedure, and
orders with no specific policy. The scan or procedure is new; the spec had only planned equipment before the hidden service.
[test-cases-brief.md](test-cases-brief.md) asks another session to write the cases and answers, so the agent's builder doesn't
see them.

**The rule for this round.** No code changes for a single service. A fix has to be one that would help any service.

**Known limits.** Medicare only, FHIR charts only. The simple version is still handed the right policy, so it can't be
compared on finding a policy or on the no-policy group.

## Local policies with a blank revision date (2026-12-28)

**What failed.** The reader refused some local policies, saying no version was in effect. It used only CMS's revision date,
which is blank when a policy has never been revised. That was 78 of the 856 active local policies in the index. CPAP's policy
has a revision date, so the CPAP cases never showed it.

**What we changed.** If the revision date is blank, the reader uses the original effective date. A filled-in revision date
still comes first. All 78 have an original date, and none has an earlier version with a revision date.

**Check.** On a test date of 2026-12-01, 70 of the 78 now open. The other 8 are correctly refused because they start later.

**Fairness.** The problem was reported to this session before the agent ran on any new case, without naming a policy or case.
The fix applies to every local policy and changes no prompt, threshold or service rule.

## National policies with no effective date (2026-12-28)

**What failed.** The reader refused 75 of the 345 national policies because it couldn't find an effective date.

**How CMS describes them.** In the date field, all 75 say: "This is a longstanding national coverage determination. The effective
date of this version has not been posted." None has an end date, and CMS still lists them. That suggests they are still in
force, but we found no CMS page that says so. We checked one policy page, the API guide and the help page, not every CMS page.

**What we changed.**

- National policies with no date now open. The date shows as "unknown", with a note that includes CMS's own words.
- We don't say such a policy was in effect on the order date, because code can't check that.
- The note goes to the agent, and to the person approving the checklist if the checklist quotes that policy.
- Local policies with no date at all are still refused. No active one in the index is like that.
- The simple version now gets the same policy notes as the agent. Before, it got none, which was unfair to it.

**Check.** On a test date of 2026-12-01, all 345 national policies open: 270 with a date and 75 with the note.

**Fairness.** Like the last fix, this was reported without naming a case, came before any run on the new cases, and applies to
every national policy. It can change which linked policies the simple version receives, so its CPAP scores came from a
slightly different setup.

### A missing date never blocks a policy (Damon's decision, 2026-12-28)

Any policy CMS lists without an effective date is now assumed to be in effect on the order date. This replaces two choices
above: refusing local policies with no date, and a note saying code "could not confirm" the date, which could have made the
agent hesitate for no good reason. The note now states the assumption and tells the agent to use the policy as usual.

Policies are still refused if CMS says they were retired by the order date, or if every version starts after it. Today the
rule affects the same 75 national policies. No active local policy or article in the index lacks every date.

## A third system: combined (2026-12-28)

**What we saw.** On the new test groups, each case graded on its worst of three runs:

| Group | Agent, overall result correct | Simple version |
|---|---|---|
| Glucose monitor | 6 of 6 | 6 of 6 |
| Oxygen | 3 of 6 | 5 of 6 |
| Procedure | 4 of 4 | not run |

The agent chose the right policy in all 16 cases. It also stopped without a checklist in all 9 no-policy runs; its messages
haven't been judged yet. Item-level scores are on hold while the scorer is corrected. The 93 runs cost $18.29, with no crashes.

**The decision (Damon's).** Leave both systems as they are and build a cheaper third one beside them. A small agent finds the
policy, because that is open-ended. The simple version's single call checks the chart, because that has a fixed shape.

**What we built.** `coverage_agent/combined.py`. The search reuses the agent's loop, limits and log with a new short prompt and
five tools: four for reading, and one to propose a policy or stop. The check calls the simple version's own code. A person
approves the policy, then the findings. If the search stops, there is no check. Cost and time are saved for each step.

**What it gives up.**

- No one approves the checklist before the chart is checked. Both arrive together at the end.
- A person can reject the findings but can't send them back, because one call can't revise. A rejected run has no result.
- The model compares dates and numbers itself. In the agent, code does that.
- The simple version doesn't verify quotes. Code now checks them afterwards and warns the person. No status changes.
- The check has no time or dollar limit of its own, only a cap on reply length.

**Checks.** All 195 free tests pass. One paid run of CPAP case_01 finished without errors or quote warnings: $0.033 and 17
seconds to find the policy, $0.153 and 30 seconds to check the chart, $0.186 in total. About $0.10 of that was storing the policy
text for reuse, which later runs on the same policy within a few minutes mostly avoid. It has not been scored.

**Before grading.** The scorer knows the simple version's way of saving "confirm with others" items only by the name "baseline".
Until it also knows "combined", those items would be wrongly marked as gaps.

**Fairness.** Scores from these groups shaped this design, so they are no longer a fresh test of it. We didn't look into what
caused the oxygen failures. A final claim needs new cases.

**Could a fixed search replace the search agent?** Partly. Looking up the order's billing code returned exactly one policy
title, the right one, for all 23 coded orders (CPAP, glucose monitor and oxygen). The 7 procedure and no-policy orders have no
code, so something still has to choose words, try again and decide when nothing fits. Not built.

## Final scores, and the decision to publish (2026-12-29)

**What we ran.** The combined version ran once per case on all four new groups, was frozen, then ran twice more: 57 runs, no
crashes, $5.28. Its code, prompts, config and policy index were the same for all three runs of each case.

**The scores.** Right overall result, counting every run on an order with a matching policy:

| | Full agent | Simple version | Combined |
|---|---|---|---|
| Glucose monitor and oxygen | 30 of 36 | 35 of 36 | 34 of 36 |
| All three groups | 42 of 48 | not run on the procedure | 46 of 48 |
| Average cost per run, all 19 cases | $0.27 | not run on all | $0.09 |

The full agent and the combined version chose the right policy every time, and stopped properly in all 9 no-policy runs each.

**The decision (Damon's).** Recommend the combined version, and keep the full agent as the first version, for comparison.

**What we left alone.** Eight of the nine wrong results were false alarms on complete oxygen charts. Fixing them now would mean
tuning the prompts to the test.

**What this doesn't show.** Earlier scores on these cases shaped the combined version, so this isn't a fresh test of it. Only AI
has checked these cases and answers against the policies. No biller or clinician has.

[RESULTS.md](RESULTS.md) has the full comparison, the corrections to the oxygen key and the remaining limits.
