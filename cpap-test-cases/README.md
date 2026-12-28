# CPAP coverage-readiness test cases

Eleven synthetic charts for testing a coverage-readiness agent. No real patient data.

- `charts/`: one FHIR R4 bundle per case. Notes are base64 text in `DocumentReference`. Give the agent only these.
- `answer_key.json`: expected results, evidence quotes, flags and "must not" behaviors. Keep it away from the agent.
- `review-copy.md`: charts and expected results in readable form, for a biller or clinician to check.
- `build_cases.py`: rebuilds everything above. `check_cases.py`: checks it.

Item statuses: `met`, `not_met`, `not_found`, `needs_human_review`.
Overall: `documentation_looks_complete`, `gaps_found`, `needs_human_review`.
Any item needing review makes the overall result `needs_human_review`. Item C is a supplier handoff and never counts as a gap.

Not yet confirmed: the required elements of the written order (item D), and expert review of the answer key.
