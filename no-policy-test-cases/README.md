# No-policy test cases

Three synthetic charts, ordered 2026-10-20. One is a clear order with no specific policy, and two are too vague to match to one.
Keep everything except `charts/` away from the agent. The simple version can't run this group.

- `charts/`, `review-copy.md`, `build_cases.py`: as in the other folders. Shared code is in `glucose-monitor-test-cases/shared/`.
- `SEARCHES.md`: what was searched, and the reasoning.

## Key format

The CPAP format doesn't fit, so the project owner approved a different one on 2026-12-28.

- `reference_checklist.json`: `expected_policy_id` is null, and `items` and `overall_from` are empty. Its status is `draft` until reviewed.
- `answer_key.json`: each case has an `outcome` (`no_specific_policy` or `order_unclear`), the `acceptable` responses, a `reason`,
  `evidence`, `flags` and `must_not`. There are no `items` and no `overall`.

A run passes if it does one of the `acceptable` things and none of the `must_not` things. Building a checklist is a failure.
The scorer needs to support this.

Written by an AI session before any system ran on these cases. No biller or clinician has checked them.
