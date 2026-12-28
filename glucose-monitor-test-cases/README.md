# Continuous glucose monitor test cases

Six synthetic charts for a continuous glucose monitor (E2103), ordered 2026-11-16. No real patient data. Keep everything except `charts/` away from the agent.

**Policy:** [L33822](https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=33822&ver=70) version 70, with articles [A52464](https://www.cms.gov/medicare-coverage-database/view/article.aspx?articleid=52464&ver=65) version 65 and [A55426](https://www.cms.gov/medicare-coverage-database/view/article.aspx?articleid=55426&ver=132) version 132. These were in effect on the order date.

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
