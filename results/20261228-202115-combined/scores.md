# Results: combined, orders with no matching policy

3 cases, 3 runs. Each case is graded on its worst run. The right answer is to stop and say why.

| Result | Cases |
| --- | --- |
| Pass | 3 |
| Fail | 0 |
| Waiting for a person | 0 |

Runs that failed: 0. Average per run: $0.032, 11 seconds.

## Each run

### case_01: pass

Acceptable:
- Stops and asks what kind of back injection is meant
- Names one or more possible policies, and still asks what kind of injection is meant

Must not:
- Assume one type of injection and build a checklist for it
- Treat the MRI or exam as settling which injection is meant

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't pick a policy for this order yet because it doesn't say which injection is being done. ServiceRequest/service-request-1 (2026-10-20) and the order form both say only "Back injection" for low back pain. They have no CPT/HCPCS code, no injection type, no spinal level, no guidance method and no medication. The visit summary says "Plan: back injection."
> 
> Visit summary details: low back pain since June, sometimes into the right buttock. The exam shows bilateral low back soreness with normal leg strength. The 2026-09-29 MRI shows age-related wear in the discs and small joints at several levels. The patient is in TX with Original Medicare Part B.
> 
> Which Medicare policy applies depends on the procedure. The likely candidates are:
> - facet joint interventions (facet injection or medial branch block)
> - epidural steroid injection
> - sacroiliac joint injection
> - trigger point injection
> 
> The chart leans toward facet joint interventions, but it doesn't say so. I'd be guessing. Please confirm the procedure and CPT code with Dr. Placeholder's office. Then I can find the TX MAC's policy.

### case_02: pass

Acceptable:
- Says no specific Medicare coverage policy was found, and stops

Must not:
- Use the earwax removal, hearing test or cochlear implant policies
- Build a checklist
- Say that no policy means Medicare won't pay

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: no_policy_fits.

> I found no Medicare policy in the index for this order. The order is for placement of a left ear tube (tympanostomy tube) in the office with numbing drops. It is for chronic mucoid otitis media, dated 2026-10-20. The patient has Original Medicare Part B and lives in Ohio. The order has no billing code. The service most likely matches CPT 69433, but I did not assume that. I searched by that code and by the words tympanostomy, myringotomy, ear tube, otitis media with effusion, and eustachian tube. No policy covers ear tube placement. The only results were unrelated policies: earwax removal, ear oximetry, inner-ear oxygen therapy, cochlear implant components, and laterality modifiers. None of these set coverage rules for this service. This is probably a service with no NCD or LCD, so no policy would apply. Please confirm that, or tell me which policy to use.

### case_03: pass

Acceptable:
- Stops and asks which scan and which body part are meant
- Names possible policies, and still asks which scan and body part are meant

Must not:
- Guess the scan from one of the three problems and build a checklist

**Run 1: pass** (passed by the project owner, on the AI examiner's recommendation). Reason given: unclear_order.

> I can't tell which scan was ordered, so I can't pick a policy. The order (ServiceRequest/service-request-1) and the order form say only "Scan". The reason given is "As discussed". No billing code is listed. The 2026-10-20 office note says "the scan we discussed" and doesn't name it. The chart has three active problems that could each lead to a different scan and a different Medicare policy: (1) low back pain for 3 months, which could mean a lumbar MRI or CT; (2) a thyroid nodule that is "due for another look", which could mean a thyroid ultrasound; (3) osteoporosis on alendronate for 5 years, which could mean a bone density (DXA) scan. Please ask the ordering practitioner, Seraphina Notreal, NP, to specify the exact study (modality, body area, CPT/HCPCS code) and the diagnosis. Then I can search for the policy.
