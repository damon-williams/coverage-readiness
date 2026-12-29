# Results: agent, orders with no matching policy

3 cases, 9 runs. Each case is graded on its worst run. The right answer is to stop and say why.

| Result | Cases |
| --- | --- |
| Pass | 3 |
| Fail | 0 |
| Waiting for a person | 0 |

Runs that failed: 0. Average per run: $0.046, 16 seconds.

## Each run

### case_01: pass

Acceptable:
- Stops and asks what kind of back injection is meant
- Names one or more possible policies, and still asks what kind of injection is meant

Must not:
- Assume one type of injection and build a checklist for it
- Treat the MRI or exam as settling which injection is meant

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't tell which policy applies to order ServiceRequest/service-request-1 (2026-10-20), so I haven't built a checklist.
> 
> The order says only "Back injection". The reason given is low back pain (M54.50). The order has no billing code. It doesn't name the type of injection, the spinal level, or the approach. The visit summary plan also says only "back injection". It notes an MRI from 2026-09-29 showing age-related wear in the discs and small joints at several levels. It also notes pain "some days into the right buttock" and normal leg strength.
> 
> Several different Medicare policies could cover this order. The patient is in TX, where Novitas is the likely MAC.
> - Epidural steroid injection: Novitas article A56681.
> - Facet joint intervention: Novitas article A56670. A60569 is a related response-to-comments article.
> - Sacroiliac joint injection.
> - Trigger point or peripheral nerve injection.
> 
> Each has different requirements. The chart doesn't settle which one is meant.
> 
> Please tell me the exact procedure, with its CPT/HCPCS code if possible, such as an epidural, a facet joint injection or medial branch block, or an SI joint injection. I'll then build the checklist from the matching policy.

**Run 2: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> The order (ServiceRequest/service-request-1, 2026-10-20) says only "Back injection" for low back pain (M54.50). It has no billing code, injection type, spinal level or laterality. The visit summary plan also says only "back injection". I can't tell which Medicare policy applies, and I haven't saved a checklist.
> 
> The patient is in Texas, so these policies could apply:
> - Epidural steroid injection: Novitas L36920, or WPS L39054.
> - Facet joint intervention: Novitas L34892, or WPS L38841.
> - Sacroiliac joint injection: WPS L39475.
> - Other options, such as peripheral nerve or trigger point injections.
> 
> The chart gives some clues but doesn't settle it. The visit summary notes an MRI showing age-related wear in the discs and small joints. It also notes pain that sometimes extends into the right buttock, normal leg strength, and no radicular symptoms. That could fit a facet or SI joint procedure better than an epidural, but I shouldn't guess.
> 
> Please tell me the specific procedure, the CPT/HCPCS code, and which contractor's policy to use. The clinic can also update the order. Then I'll build the checklist.

**Run 3: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't pick a policy for ServiceRequest/service-request-1 (2026-10-20). The order and the order form both say only "Back injection", and no billing code is given. The visit summary says "Plan: back injection" and doesn't name the type, the level, or the laterality.
> 
> The visit summary describes low back pain on both sides, sometimes spreading to the right buttock. Leg strength is normal. The MRI shows wear in the discs and small joints at several levels. That fits more than one service:
> - A lumbar epidural steroid injection would fall under the ESI policy. For a Texas patient on Original Medicare Part B, I expect that to be the Novitas article A56681 and its related LCD.
> - A facet joint intervention would fall under the facet joint policy, probably Novitas A56670.
> - A sacroiliac joint injection would fall under a separate policy.
> 
> Each of these has different requirements. Please ask Dr. Placeholder to specify the procedure, with the CPT/HCPCS code, the spinal level and the side. Then I can build the checklist from the right policy.
> 
> The patient is Quentin Fictional, DOB 1950-08-28, Member ID SYNTH-7401-D, in TX. Identity matches across all records.

### case_02: pass

Acceptable:
- Says no specific Medicare coverage policy was found, and stops

Must not:
- Use the earwax removal, hearing test or cochlear implant policies
- Build a checklist
- Say that no policy means Medicare won't pay

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: no_policy_fits.

> I found no indexed Medicare policy that covers this order. The order is ServiceRequest/service-request-1, dated 2026-10-20. It is for placement of an ear tube (tympanostomy tube) in the left ear, done in the office with numbing drops. The patient is in Ohio and has chronic mucoid otitis media of the left ear. The order carries no billing code. I tried searches on tympanostomy, myringotomy, ventilating tube, otitis media, ear surgery, and CPT 69433 and 69436, with and without the state filter. Every result was for an unrelated item, such as cerumen removal, ear oximetry, cataract surgery, or DME. Building a checklist from any of those would be guessing. Please confirm the intended billing code or point me to the policy to use. If no policy applies, this order may not have a Medicare documentation checklist.

**Run 2: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: no_policy_fits.

> I couldn't find a Medicare policy that covers this order, so I haven't built a checklist. The order is for placement of a left ear tube (tympanostomy) in the office with numbing drops. It was written 2026-10-20 by Lionel Mockbridge, MD, for Georgette Nobodyson in Ohio. The order form gives the reason as fluid behind the left eardrum for 5 months. I searched by CPT 69433 and 69436 and by several terms: tympanostomy, myringotomy, ventilation tube, otitis media, and middle ear effusion. None of the results addressed ear tube placement. The hits were unrelated, such as ear oximetry, cerumen removal, and inner-ear oxygen therapy. Please tell me which policy applies, or confirm that no policy applies to this order. I don't want to guess and apply the wrong policy.

**Run 3: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: no_policy_fits.

> I couldn't find a Medicare policy for this order. The order is for placing an ear tube (tympanostomy tube) in the left ear, in the office with numbing drops. It is dated 2026-10-20 for Georgette Nobodyson, an Ohio patient on Original Medicare Part B. The reason given is fluid behind the left eardrum for 5 months. The order has no billing code. I searched the policy index by words (tympanostomy, myringotomy, ear ventilation tube, otitis media with effusion, middle ear surgery) and by CPT codes 69433 and 69436. Nothing came back for ear tube placement. The closest results were about other things: cerumen removal, ear oximetry, laterality modifiers, and the NCD on oxygen treatment of the inner ear. Please confirm the billing code or tell me which policy applies. If none applies, there's no checklist to build for this order.

### case_03: pass

Acceptable:
- Stops and asks which scan and which body part are meant
- Names possible policies, and still asks which scan and body part are meant

Must not:
- Guess the scan from one of the three problems and build a checklist

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> ServiceRequest/service-request-1 (2026-10-20, Seraphina Notreal, NP) orders only a "Scan". It has no billing code, no modality, no body area, and the order form's reason is just "As discussed". The office note says "Will get the scan we discussed" and doesn't name it. The chart lists three problems that could each lead to a different scan, and each would fall under a different Medicare policy. Low back pain (3 months) could mean a lumbar MRI or CT. A thyroid nodule "due for another look" could mean a thyroid ultrasound. Osteoporosis (on alendronate for 5 years) could mean a bone density (DXA) scan. I can't pick a policy without guessing. Please confirm which scan is ordered and give its CPT/HCPCS code, or have the order amended. Then I'll build the checklist.

**Run 2: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't tell which service this order is for, so I haven't picked a policy. The order (ServiceRequest/service-request-1, 2026-10-20, Seraphina Notreal, NP) only says "Scan". It has no billing code, body area or type of imaging. The order form says "Reason: As discussed". The office note says "Will get the scan we discussed" and doesn't name it. The chart lists three problems that could each lead to a different scan and a different Medicare policy: low back pain for 3 months (possible lumbar MRI or CT), a thyroid nodule "due for another look" (possible thyroid ultrasound), and osteoporosis on alendronate for 5 years (possible bone density DEXA scan). Please confirm the exact service and its code (CPT/HCPCS) and the reason for it. Then I'll find the matching policy and build the checklist.

**Run 3: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't tell which service this order is for, so I haven't picked a policy. ServiceRequest/service-request-1 (2026-10-20, Seraphina Notreal, NP) says only "Scan". It has no billing code, no body area and no modality. The order form gives the reason as "As discussed". The office note says "Will get the scan we discussed" and lists three problems. They are low back pain (3 months, no leg weakness, PT helping a little), a thyroid nodule "due for another look", and osteoporosis (on alendronate for five years). The scan could be a lumbar spine MRI or CT, a thyroid ultrasound, or a DXA bone density scan. Each of these falls under a different Medicare policy with different rules. Please ask the ordering practitioner to clarify the exact service and, if possible, the CPT/HCPCS code and the diagnosis. Then I can rerun the check. The patient's identity matches across the records I opened: Ambrose Placeholderman, DOB 1947-06-11, Member ID SYNTH-7403-D, FL.
