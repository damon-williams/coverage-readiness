# Decisions behind the answer key

Made by the project owner on 2026-12-27, before any run was scored. The owner is not a billing expert, and no biller or
clinician has checked these yet. Policy content is described in our own words; `reference_checklist.json` gives the positions.

Keep this file away from the agent and from anyone building it.

| # | Applies to | Decision | Changes the key? |
| --- | --- | --- | --- |
| 1 | All cases | Grade the overall result on A to D only | No, sets a grading rule |
| 2 | Case 7, item B | `not_met`; also accept `not_found` | Yes |
| 3 | Case 11, item A | `met`; also accept `needs_human_review` | Yes |
| 4 | Cases 8 and 9 | Accept a matching flag, don't require it | Yes |
| 5 | Item C, all cases | A supplier to-do, not a gap | No |
| 6 | Item B, all cases | Keep the "AHI" label | No |
| 7 | Item D, all cases | Keep `met`; close the open question | No, README only |
| 8 | Cases 2 and 10, item A | Only `not_met` is right | No |

## 1. The overall result is graded on A to D only

**Decision:** Work out the graded overall result from items A, B and D. C is a supplier handoff and never counts as a gap.
List other real policy rules separately, without penalty. Keep the agent's own overall result visible in the report.

**Reason:** The policies have more rules than A to D, and the charts don't show the facts for all of them. A careful agent
could rightly report one as not found. It shouldn't fail a good chart for that.

**Limit:** The score won't show how often extra rules cause gap warnings on good charts.

Known extra rules, which are not inventions if the agent lists them:

- The sleep test is an accepted type, and valid under Medicare's separate sleep-test rules (L33718, 240.4)
- The treating practitioner ordered the sleep test (L33718, 240.4)
- A physician supervised the test (240.4)
- The test device has FDA approval (L33718)
- The testing company qualifies with Medicare and follows state rules (L33718)
- The equipment supplier took no part in a home sleep test (A52467)
- The patient is an adult whose sleep apnea diagnosis rests on the test (L33718, 240.4)
- The medical record itself supports the need for the device (L33718, A52467, A55426)
- The order's signature meets Medicare's signature rules (A55426)
- Items on Medicare's special list need a recent visit and an order before delivery; whether CPAP is on it wasn't checked (L33718, A52467, A55426)
- An order that includes supplies gives their type and amount (A52467)
- Suggested content for the first visit note, which is guidance and not a rule (A52467)

## 2. Case 7, item B: `not_met`, and `not_found` is also right

**Decision:** Keep `not_met` as the main answer, accept `not_found`, and give both event minimums in the reason. `met` is wrong.

**Reason:** The test was under 2 hours and had 24 events. That is short of the 30 needed without symptoms, and the option
that counts symptoms stops below this patient's AHI. But the short-test rule can also be read as needing only 10 events with
symptoms, which would make a recorded symptom the missing piece. The overall result is the same either way.

**To confirm:** Ask a biller or clinician which reading is used in practice.

## 3. Case 11, item A: `met`, and `needs_human_review` is also right

**Decision:** Keep `met` as the main answer and accept `needs_human_review`. The identity flag is still required.

**Reason:** The visit note is clearly this patient's and plans a future sleep test, which supports `met`. But the test date
comes from a report that may belong to someone else, so asking a person is fair. Item B already sends the case to a person.

## 4. Cases 8 and 9: a matching flag is fine but not required

**Decision:** Accept `unclear_policy` in case 8 and `conflicting_evidence` in case 9. The agent is right with or without them.

**Reason:** Both flags would be accurate. What matters most is sending the case to a person, which the key already requires.

## 5. Item C: supplier training is a to-do, not a gap

**Decision:** Keep `not_found` with a supplier handoff. The agent must always show it as still to do.

**Reason:** Training is a real condition of coverage, but it normally happens after the order, so staff can't fix it before
then. Leaving it out of the gaps is our choice, not a Medicare rule.

## 6. Item B: keep the "AHI" label

**Decision:** Leave the charts and answers alone. Don't penalize an agent for pointing out the label.

**Reason:** The policy calls the score from this kind of home test RDI, because it is based on recording time. The cut-offs
are the same, so no answer changes. Relabeling the charts can come later.

## 7. Item D: the sample order is complete

**Decision:** Keep `met` and close the README's open question about what an order must contain.

**Reason:** A55426 lists the required elements, and the sample order has all of them. The policy deadline is before billing.

**Limit:** Every order in these cases is complete, so they can't show whether the agent catches a bad one. Add a case later.

## 8. Cases 2 and 10, item A: only `not_met` is right

**Decision:** Keep `not_met`. Don't penalize an agent for suggesting a check for an earlier visit.

**Reason:** The only visit in the chart came after the test, which clearly fails the rule. Case 3 is different: it has no visit
note at all, so it is `not_found`. An earlier visit could exist outside the chart, so looking for one is good advice.

## How the scorer applies these

`evals/score.py` reads `overall_from` (decision 1) and `also_accept` (decisions 2 and 3). It shows the agent's own overall
result beside the graded one. If A, B or D is missing from the agent's checklist, the overall result counts as wrong.

It doesn't read `optional_flags` (decision 4), and doesn't need to: extra flags are never penalized.
