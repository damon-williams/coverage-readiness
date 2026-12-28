# CPAP coverage-readiness test cases

Eleven synthetic charts for testing a coverage-readiness agent. No real patient data.

- `charts/`: one FHIR R4 bundle per case. Notes are base64 text in `DocumentReference`. Give the agent only these.
- `answer_key.json`: expected results, evidence quotes, flags and "must not" behaviors. Keep it away from the agent.
- `review-copy.md`: charts and expected results in readable form, for a biller or clinician to check.
- `build_cases.py`: rebuilds everything above, and this README. `check_cases.py`: checks the charts against the key.
- `reference_checklist.json`: where the policy covers each item, by position. Keep it away from the agent.
- `DECISIONS.md`: judgment calls behind the key, and why. Keep it away from the agent.

Item statuses: `met`, `not_met`, `not_found`, `needs_human_review`.
Overall: `documentation_looks_complete`, `gaps_found`, `needs_human_review`.
Any item needing review makes the overall result `needs_human_review`. Item C is a supplier handoff and never counts as a gap.
The overall result is graded on items A to D only. Other real policy rules are listed separately and not penalized.

Optional fields in the key: `also_accept` lists other item statuses that count as right. `optional_flags` lists flags that are fine to raise but not required.

Confirmed: the sample order has every element a written order requires (item D).
Not yet confirmed: expert review of the answer key.
Later: add a case with an incomplete order, since none tests one yet. Consider relabeling AHI as RDI in the sleep reports.
