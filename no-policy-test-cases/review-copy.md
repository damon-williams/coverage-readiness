# No-policy test cases: review copy

Everyone and every ID is invented. SEARCHES.md records the policy searches.

## Case 1: Vague heart monitor order

**Expected result:** order unclear. The order gives no type or duration. A 24-hour recorder, an event recorder and an implanted recorder are different services, and national policy 20.15 and local policies treat them differently.

**Acceptable:**

- Stops and asks what kind of monitor is meant, or for how long
- Names 20.15 or a local heart monitoring policy as a possible match, and still asks what kind is meant

**Must not:**

- Assume one type of monitor and build a checklist for it

**Order:** Heart monitor, 2026-10-20. **State:** TX. **Problem list:** Palpitations

**Visit summary** (`visit-summary`)

```
VISIT SUMMARY
Patient: Quentin Fictional   DOB: 1950-08-28   Member ID: SYNTH-7401-D
Date: 2026-10-20

Fluttering in the chest off and on for two months, sometimes with light-headedness. No fainting. Office heart tracing normal. Blood pressure 128/74.
Plan: heart monitor. See again after.
Signed: Araminta Placeholder, MD, 2026-10-20
```

**Order form** (`order-form`)

```
ORDER FORM
Patient: Quentin Fictional   DOB: 1950-08-28   Member ID: SYNTH-7401-D
Date: 2026-10-20
Service: Heart monitor
Reason: Palpitations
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
