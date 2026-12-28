# Decisions behind the answer key

Made by the AI session that wrote the cases, on 2026-12-28, before any run. Keep this file away from the agent.

## 1. Case 3, item B: `not_found`

The walking result is low enough, but this path needs three readings from one session and the one with oxygen is blank. It may
have been done and not written down, so it is missing evidence, not a failed rule.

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

## 6. Other real rules, not graded

- Notes on factors such as skin pigmentation, age or altitude, "when applicable" (L33797, 240.2)
- Sleep apnea must be treated before testing. No patient here has it (L33797)
- Retesting between days 61 and 90 for the second group, which applies to case 2 later (A52514)
- Portable equipment rules, flow rates and billing modifiers (L33797, A52514)
- Written order and visit before delivery, if the device is on the required list. Not checked (A52514, A55426)

## Doubts for the reviewer

- Case 3 orders portable oxygen only. Is that realistic for a patient who qualifies during exercise?
- Case 4 could be seen as a simple charting error. The key still sends it to a person.
