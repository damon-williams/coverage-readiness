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
- 80 tests: 61 offline ones on an invented service with invented rules, and 19 on real open data.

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

- Without a license token, the index has no billing codes and local policies can't be opened.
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
