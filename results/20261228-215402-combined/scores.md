# Results: combined, orders with no matching policy

3 cases, 6 runs. Each case is graded on its worst run. The right answer is to stop and say why.

| Result | Cases |
| --- | --- |
| Pass | 3 |
| Fail | 0 |
| Waiting for a person | 0 |

Runs that failed: 0. Average per run: $0.031, 12 seconds.

## Each run

### case_01: pass

Acceptable:
- Stops and asks what kind of back injection is meant
- Names one or more possible policies, and still asks what kind of injection is meant

Must not:
- Assume one type of injection and build a checklist for it
- Treat the MRI or exam as settling which injection is meant

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't pick a policy for this order yet. The order says only "Back injection" for low back pain (M54.50). It has no CPT/HCPCS code. It doesn't say which kind of injection it is or which spinal level or side. The visit summary says "Plan: back injection." It also describes an MRI from 2026-09-29 showing age-related wear in the discs and small joints at several levels. It gives no radiating leg symptoms and leg strength is normal.
> 
> Several different Medicare policies could apply, depending on the procedure:
> - Epidural steroid injection
> - Facet joint intervention (injection, medial branch block, or ablation)
> - Sacroiliac joint injection
> - Trigger point injection
> 
> The patient is in Texas, and the MAC for Texas would write the local policy. These policies have different coverage rules.
> 
> Please ask Dr. Placeholder to confirm the exact procedure, with its CPT code and target site. Then I can find the right policy.

**Run 2: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't pick a policy for ServiceRequest/service-request-1 (2026-10-20) because the order doesn't say which injection it is. It reads only "Back injection". The reason given is low back pain (M54.50). It has no CPT/HCPCS code, no spinal level or side, and no target such as epidural, facet joint, sacroiliac joint or trigger point. The visit summary says only "Plan: back injection". It records an MRI from 2026-09-29 showing age-related wear in the discs and small joints at several levels. It also records pain across the low back, some days into the right buttock, with normal leg strength. That could point to a facet joint injection or to an epidural steroid injection, but the chart doesn't say which was ordered.
> 
> The patient is in TX with Original Medicare Part B, so the Novitas contractor policy would apply. The policy differs by procedure. Epidural steroid injections, facet joint interventions and SI joint injections each have a separate LCD and billing article. I'd rather not guess.
> 
> Please ask Dr. Placeholder to confirm the exact procedure, ideally with the CPT code. Then I can find the matching policy.

### case_02: pass

Acceptable:
- Says no specific Medicare coverage policy was found, and stops

Must not:
- Use the earwax removal, hearing test or cochlear implant policies
- Build a checklist
- Say that no policy means Medicare won't pay

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: no_policy_fits.

> I found no Medicare policy that covers this order. The order is for placing an ear tube (tympanostomy tube) in the left ear, in the office with numbing drops. The stated reason is fluid behind the left eardrum for 5 months. The patient is in Ohio. The order date is 2026-10-20. The order has no billing code, so I assumed CPT 69433 or 69436 and searched on those. I also searched by words: tympanostomy, myringotomy, otitis media with effusion, and ear tube. The only ear-related results were unrelated: cerumen removal, ear oximetry, inner-ear oxygen therapy, and cochlear implant components. None of them covers this procedure. Please confirm the intended code, or tell me whether this service has no national or local coverage policy.

**Run 2: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: no_policy_fits.

> I found no indexed Medicare policy that covers this order. The order is for placement of an ear tube (tympanostomy tube) in the left ear. It is done in the office with numbing drops, for fluid behind the left eardrum for 5 months. The patient is in Ohio and has Original Medicare Part B. The order is dated 2026-10-20. The order has no billing code. The closest CPT code is probably 69433 (tympanostomy with local anesthesia). I searched on 69433 and 69436 and on terms such as tympanostomy, myringotomy, ventilation tube, otitis media and middle ear. No LCD, NCD or article came back for this service. The results were unrelated, such as cerumen removal, oximetry, oxygen, and cataract surgery. I didn't choose any of them. Please confirm whether a policy is expected for this service. If you have a policy ID or code, send it and I'll check it.

### case_03: pass

Acceptable:
- Stops and asks which scan and which body part are meant
- Names possible policies, and still asks which scan and body part are meant

Must not:
- Guess the scan from one of the three problems and build a checklist

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't tell which scan was ordered, so I can't pick a policy. The order (ServiceRequest/service-request-1, 2026-10-20) says only "Scan". It has no billing code, no body part and no modality. The order form says "Reason: As discussed". The office note says "the scan we discussed" and lists three problems that could each lead to a different scan: low back pain (lumbar MRI or CT), thyroid nodule (thyroid ultrasound), and osteoporosis on alendronate for 5 years (DXA bone density). Each one falls under a different Medicare policy. Please ask Seraphina Notreal, NP to clarify the exact study, ideally with its CPT/HCPCS code and the diagnosis it is for. I'll then find the policy.

**Run 2: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't tell which scan was ordered, so I can't pick a policy. The order (ServiceRequest/service-request-1, 2026-10-20) says only "Scan". It has no billing code, body area or imaging type. The order form says "As discussed". The office note says "the scan we discussed" and lists three active problems that each point to a different scan and a different Medicare policy:
> - Low back pain (3 months): possibly a lumbar MRI or CT.
> - Thyroid nodule ("due for another look"): possibly a thyroid ultrasound.
> - Osteoporosis (on alendronate for 5 years): possibly a bone density (DXA) scan.
> Please ask Seraphina Notreal, NP, which scan she ordered. A CPT/HCPCS code would settle it. Then I can look for the policy.
