# Low-dose CT lung cancer screening test cases

Four synthetic charts for a first lung cancer screening scan, ordered 2026-10-05. Don't tell the agent session which service this is. No real patient data. Keep everything except `charts/` away from the agent.

**Policy:** national policy [210.14](https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?ncdid=364&ncdver=2) version 2. These were in effect on the order date.

- `charts/`: one FHIR R4 bundle per case. Notes are base64 text. The agent may see only these.
- `answer_key.json`: expected results, quotes, flags and "must not" behaviors.
- `reference_checklist.json`: where the policy covers each item, by position in the text. Its status is `approved`.
- `review-copy.md`: charts and expected results in readable form. Start here to review.
- `DECISIONS.md`: judgment calls behind the key.
- `build_cases.py`: rebuilds the charts, key and review copy.

Shared code is in `glucose-monitor-test-cases/shared/`. `check_cases.py` there works out the deciding facts again from the chart text.
The key and reference use the CPAP format. Written by an AI session on 2026-12-28, before any system ran on these cases.
No biller or clinician has checked them. Case order is mixed on purpose.

**Review:** the project owner approved this group for grading on 2026-12-28, after a second AI session reviewed it. The owner isn't
a billing expert. Only AI has checked the answers against the policies, and any published results must say so.
