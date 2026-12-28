# Brief: test cases beyond CPAP

For the session that writes and scores test cases. The session that builds the agent must not see the answers.

## Goal

Find out whether the agent works for different patients and orders, not just CPAP. We want an honest result, not a pass.

## What to write

Make one folder per group, set up like `cpap-test-cases/`, with charts in `charts/case_01.json` and so on.

| Folder | Cases | Service |
| --- | --- | --- |
| `glucose-monitor-test-cases/` | 6 | Continuous glucose monitor (L33822, from the spec) |
| `oxygen-test-cases/` | 6 | Home oxygen (L33797, from the spec) |
| `procedure-test-cases/` | 4 | One scan or procedure. You choose it; don't tell the agent session |
| `no-policy-test-cases/` | 3 | Orders with no specific policy, or too unclear to match to one |

Keep each folder to one policy: the simple version is given one policy per folder. It can't run the no-policy group, because
it can't search.

**Choosing the scan or procedure**

- It has a specific Medicare policy with documentation rules that a chart can meet or miss.
- It isn't home medical equipment, and its rules look different from the other groups.
- If the policy is local, the chart must show the patient's state, and the policy must cover that state.
- It isn't the spec's "hidden service". That stays separate, for after the agent is frozen.

**Choosing the no-policy orders**

- Include at least one clear order with no specific policy, and at least one order that is too vague.
- Search national policies, local policies and articles, and record what you searched. "I didn't find one" isn't enough.
- If a broad policy could reasonably apply, choose another order or say in the key which answers are acceptable.

## Mix of cases

In each of the first three groups, include:

- one clean, complete chart
- one with evidence missing
- one where the evidence is there but fails a rule
- one that needs a person, such as conflicting or borderline evidence

Use the two extra glucose monitor and oxygen cases for rules particular to that policy. Vary the patients, note styles and
wording between groups. Don't reuse the CPAP charts with the service swapped.

## Chart rules

- Synthetic patients only, using obviously made-up names and IDs.
- Use the CPAP charts' FHIR format: one patient, one active order with a date, and notes as attached text.
- Use the request type that fits, such as `DeviceRequest` for equipment or `ServiceRequest` for a scan or procedure.
- Each attached document states the patient's name, birth date and member ID, unless a mismatch is the test.
- **Don't use CPT codes.** They are licensed and this project will be published. Describe the scan or procedure in words.
  HCPCS Level II codes, such as those starting with E, are fine.
- Nothing in a chart, including its ID, may hint at the expected answer.

## Answers and scoring

- Work from the policy version in effect on the order date, and record its ID, version and source link.
- Write the reference checklist and answer key **before** any system runs on the cases.
- Use the same key format as CPAP. If a case doesn't fit it, tell Damon before changing the format.
- Have someone other than the author review the checklists and keys. If only another AI session did, say so in the published results.
- Don't commit policy text beyond short quotes.

Check that the scorer handles:

1. **Items to confirm with others.** An item in `result.json` may have a `confirm` list. It keeps the status `not_found`, but
   isn't a gap and is never "met". An item can still have a real gap alongside the fact to confirm.
2. **No policy.** Correctly finding none is a pass. Inventing a checklist is a failure.
3. **Different policies.** Nothing in the scorer should assume CPAP.
4. **Crashed runs.** These count as failures.

## Keep the test fair

- Write cases from the policies. Don't read `coverage_agent/`, `runs/` or `BUILD_LOG.md`, and don't tailor cases to the agent.
- Don't edit `coverage_agent/`, `evals/run.py` or this brief.
- Don't change a key to get a pass. If one looks wrong, stop and tell Damon.
- The agent session may open only `charts/` in each folder.

## When you're done

Give Damon a full summary, including the chosen procedure and any doubts. Then give a separate message to pass to the agent
session, with **only** this: the folders are ready, the number of cases in each, whether the scorer is ready, and the policy
ID for each folder the simple version will run. Leave out expected results, what each case tests and the review notes.
