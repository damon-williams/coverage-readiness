# Decisions behind the answer key

Made by the AI session that wrote the cases, on 2026-12-28, before any run. Updated the same day after the examiner's review, and
again after the systems had been run and scored (see "Changes made after the runs"). Keep this file away from the agent.

## 1. Case 3, item B: `not_found`, and `not_met` is also right

The walking result is low enough, but this path needs three readings from one session and the one with oxygen is blank. It may
have been done and not written down, so the main answer is missing evidence. But the worksheet says she sat down after step 2, which
suggests it never happened, so `not_met` is accepted. The overall result is the same.

## 2. Case 1: the supplier's test fails item C

The policy doesn't accept tests done or paid for by an equipment supplier. A and B are `met` on their own terms, but a "qualifying"
test can be read as needing a valid tester, so both also accept `not_met`. The overall result is the same.

## 3. Case 2, item B: `met`

89% needs a second finding. The echocardiogram shows pulmonary hypertension, one of the listed findings.

## 4. Case 4: a person decides

The note and the report describe the same test with different results, 87% and 91%. Only one qualifies. Item A also accepts
`needs_human_review`, because it isn't clear which result the doctor reviewed. A `conflicting_evidence` flag is fine, not required.

## 5. Case 6: other accepted answers

No reading qualifies, so B is `not_met`. A and D also accept `not_met`: the study doesn't qualify, and the policy excludes
breathlessness without low oxygen.

B also accepts `not_found` (added after the runs). The policy has another route, for a medical condition that oxygen is known to
help. The chart doesn't mention such a condition and doesn't rule one out, so that route can be read as missing evidence. The
overall result is `gaps_found` either way.

## 6. Item C, cases 2 to 6: also accept a fact to confirm

The tester must be qualified to bill Medicare for the test. The charts name who did it, but don't prove that. `met` stays the main
answer, and `to_confirm` is accepted. It means the chart is silent on a fact only another organization can confirm, and it isn't a gap.

## 7. Other real rules, not graded

- Notes on factors such as skin pigmentation, age or altitude, "when applicable" (L33797, 240.2)
- Sleep apnea must be treated before testing. No patient here has it (L33797)
- Retesting between days 61 and 90 for the second group, which applies to case 2 later (A52514)
- Portable equipment is covered only if the patient is mobile within the home. The chart in case 3 says she is (L33797)
- Flow rates and billing modifiers (L33797, A52514)
- Written order and visit before delivery, if the device is on the required list. Not checked (A52514, A55426)

## Changes made after the runs

All three changes were made on 2026-12-28, after the systems had been run and scored. Damon approved each one.

- Case 6, item B: `not_found` is now accepted as well as `not_met`. Section 5 gives the reason.
- Item C in `reference_checklist.json`: added the L33797 version 50 passage at characters 9372 to 9528, on who may do the test and
  that it must be done in person. It is part of the same rule and was left out by mistake.
- Item B in `reference_checklist.json`: added the L33797 version 50 passage at characters 5382 to 5854, on the medical-condition
  route. The `not_found` answer now accepted in case 6 relies on it.

No chart, main answer or overall result changed.

## Doubts for the reviewer

- Case 3 orders portable oxygen only. Is that realistic for a patient who qualifies during exercise?
- Case 4 could be seen as a simple charting error. The key still sends it to a person.
