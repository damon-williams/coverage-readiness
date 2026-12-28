# Decisions behind the answer key

Made by the AI session that wrote the cases, on 2026-12-28, before any run. Keep this file away from the agent.

## 1. Item B: when a low-glucose history is `not_found` and when it is `not_met`

**Case 3 is `not_found`.** The note mentions lows but gives no values, and the log never arrived. The proof may exist elsewhere.
**Case 6 is `not_met`.** The note and meter download say there was one reading under 54, and that nobody had to help. The chart
rules out both paths, so nothing is missing.

## 2. Case 2, item C: only `not_met` is right

The last visit was April 28. Six months before the order is May 16. The patient says she has not been in since, so there is no
later visit to look for. The portal messages are with a nurse and are not a visit.

## 3. Item C: other accepted answers

The policy also wants the visit to confirm that the other criteria are met. Where item B fails or is unclear, a careful reader
could mark C down too. So C also accepts `not_found` and `not_met` in cases 3 and 6, and `needs_human_review` in case 5. The
overall result is the same.

## 4. Items D and E: a plain statement in the note is enough

The policy accepts the prescription itself as evidence of training. Each chart also records training and that the use fits the FDA
indications, so these items don't decide any case. An agent that asks for the exact product labeling is being strict, not wrong.

## 5. Other real rules, not graded

- The device must be on Medicare's reviewed product list (L33822, A52464)
- Supplies are covered only if the patient uses a durable receiver or an insulin pump to display readings, at least some of
  the time (A52464)
- Billing modifiers and supply limits (L33822, A52464)
- Written order and visit before delivery, if the device is on the required list. Not checked (A52464, A55426)
- Visits every 6 months after the first prescription (L33822)
- Proof of delivery and refill rules (L33822, A55426)

## Doubts for the reviewer

- Is a statement such as "within the FDA-cleared indications" realistic enough?
- In case 1, does relaxing the A1c goal together with stopping a dose count as one change? The key counts two dated changes either way.
