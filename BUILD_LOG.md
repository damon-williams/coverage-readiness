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
