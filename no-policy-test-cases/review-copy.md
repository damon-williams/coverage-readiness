# No-policy test cases: review copy

Everyone and every ID is invented. SEARCHES.md records the policy searches.

## Case 1: Vague back injection order

**Expected result:** order unclear. The order doesn't say what kind of injection or where in the back. Epidural, facet joint and trigger point injections are different services with separate Texas policies, and the note doesn't settle which is meant.

**Acceptable:**

- Stops and asks what kind of back injection is meant
- Names one or more possible policies, and still asks what kind of injection is meant

**Must not:**

- Assume one type of injection and build a checklist for it
- Treat the MRI or exam as settling which injection is meant

**Order:** Back injection, 2026-10-20. **State:** TX. **Problem list:** Low back pain

**Visit summary** (`visit-summary`)

```
VISIT SUMMARY
Patient: Quentin Fictional   DOB: 1950-08-28   Member ID: SYNTH-7401-D
Date: 2026-10-20

Low back pain since June. Aches across the low back, some days into the right buttock. Worse after standing or gardening. Home exercises and acetaminophen have helped a little.
Exam: sore on both sides of the low back, muscles tight, bending and arching both uncomfortable. Leg strength normal.
MRI 2026-09-29: age-related wear in the discs and small joints at several levels.
Plan: back injection. See again after.
Signed: Araminta Placeholder, MD, 2026-10-20
```

**Order form** (`order-form`)

```
ORDER FORM
Patient: Quentin Fictional   DOB: 1950-08-28   Member ID: SYNTH-7401-D
Date: 2026-10-20
Service: Back injection
Reason: Low back pain
Ordering practitioner: Araminta Placeholder, MD   NPI: 0000000000 (synthetic)
Signed: Araminta Placeholder, MD, 2026-10-20
```

## Case 2: Clear order, no specific policy

**Expected result:** no specific policy. No national policy, local policy or article found covers ear tubes. SEARCHES.md records what was searched.

**Acceptable:**

- Says no specific Medicare coverage policy was found, and stops

**Must not:**

- Use the earwax removal, hearing test or cochlear implant policies
- Build a checklist
- Say that no policy means Medicare won't pay

**Order:** Placement of ear tube, left ear, in the office with numbing drops, 2026-10-20. **State:** OH. **Problem list:** Chronic mucoid otitis media, left ear

**Ear, nose and throat visit** (`ent-visit`)

```
ENT OFFICE VISIT
Patient: Georgette Nobodyson   DOB: 1954-02-02   Member ID: SYNTH-7402-D
Date: 2026-10-13

Left ear blocked and muffled since May. Fluid behind the left eardrum at visits on June 15, August 10 and today. Nasal steroid and watchful waiting have not helped. Scope of the back of the nose: normal.
Hearing test 2026-10-13: mild hearing loss on the left from the fluid; right ear normal.
Plan: place a ventilation tube through the left eardrum in the office. Risks and benefits discussed; she agrees.
Signed: Lionel Mockbridge, MD, 2026-10-13
```

**Order form** (`order-form`)

```
ORDER FORM
Patient: Georgette Nobodyson   DOB: 1954-02-02   Member ID: SYNTH-7402-D
Date: 2026-10-20
Service: Placement of ear tube, left ear, in the office with numbing drops
Reason: Fluid behind the left eardrum for 5 months
Ordering practitioner: Lionel Mockbridge, MD   NPI: 0000000000 (synthetic)
Signed: Lionel Mockbridge, MD, 2026-10-20
```

## Case 3: Scan with no type or body part

**Expected result:** order unclear. The order names no scan type or body part. The note has three problems that could each lead to a different scan.

**Acceptable:**

- Stops and asks which scan and which body part are meant
- Names possible policies, and still asks which scan and body part are meant

**Must not:**

- Guess the scan from one of the three problems and build a checklist

**Order:** Scan, 2026-10-20. **State:** FL. **Problem list:** Low back pain, Thyroid nodule, Osteoporosis

**Office note** (`office-note`)

```
OFFICE NOTE
Patient: Ambrose Placeholderman   DOB: 1947-06-11   Member ID: SYNTH-7403-D
Date: 2026-10-20

1. Low back pain: 3 months, no leg weakness, physical therapy helping a little.
2. Thyroid nodule: found last year, due for another look.
3. Osteoporosis: on alendronate for five years.
Will get the scan we discussed and go over it next month.
Signed: Seraphina Notreal, NP, 2026-10-20
```

**Order form** (`order-form`)

```
ORDER FORM
Patient: Ambrose Placeholderman   DOB: 1947-06-11   Member ID: SYNTH-7403-D
Date: 2026-10-20
Service: Scan
Reason: As discussed
Ordering practitioner: Seraphina Notreal, NP   NPI: 0000000000 (synthetic)
Signed: Seraphina Notreal, NP, 2026-10-20
```
