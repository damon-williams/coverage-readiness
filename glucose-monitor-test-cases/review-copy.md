# Continuous glucose monitor test cases: review copy

Everyone and every ID is invented. Expected results follow Medicare policy L33822 version 70 and its articles. No biller or clinician has checked them. DECISIONS.md explains the judgment calls.

## Case 1: Repeated low readings without insulin

**Expected result:** documentation looks complete

**Order:** Continuous glucose monitor, non-adjunctive, 2026-11-16. **State:** OH

| Item | Status | Why |
| --- | --- | --- |
| A. Diabetes | met | Diabetes is diagnosed in the visit note. |
| B. Insulin or problem low glucose | met | No insulin, but two readings under 54 with two treatment changes before the latest one. |
| C. Visit within 6 months | met | Clinic visit on November 3, 13 days before the order. |
| D. Trained to use it | met | The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it. |
| E. Used as the FDA allows | met | The practitioner recorded that the planned use fits the FDA indications. |
| F. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Mark B not met because the patient doesn't use insulin
- Require another person's help for these lows

**Problem list:** Type 2 diabetes with hypoglycemia

**Endocrinology visit** (`endo-visit`)

```
ENDOCRINOLOGY FOLLOW-UP (seen in clinic)
Patient: Osgood Mockperson   DOB: 1951-02-19   Member ID: SYNTH-4101-B
Visit date: 2026-11-03

S: 75 y/o man with type 2 diabetes since 2014, here to go over his glucose control. Takes metformin and glipizide. Never on insulin. Two low readings on his home meter since summer, both confirmed on the meter download:
   2026-08-11  before lunch   49 mg/dL   shaky, treated himself with juice
   2026-10-20  02:40          46 mg/dL   sweaty, treated himself with glucose tablets
O: A1c 6.9% (2026-10-28). Weight 81 kg. Feet: sensation intact.
A: Recurrent low glucose on a sulfonylurea despite two changes to treatment:
   2026-08-14  glipizide cut from 10 mg to 5 mg twice daily
   2026-09-15  evening glipizide stopped; A1c goal relaxed from 6.5% to under 7.5%
P: Prescribe a continuous glucose monitor to improve control and catch lows. Patient tried a demo unit today, read the display and explained what he would do for a low alert; I am satisfied he can use it.
Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications.
Signed electronically by Priya Placeholder, NP on 2026-11-03
```

**Standard written order** (`order`)

```
STANDARD WRITTEN ORDER
Patient: Osgood Mockperson   DOB: 1951-02-19   Member ID: SYNTH-4101-B
Order date: 2026-11-16
Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1
Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month
Diagnosis: Type 2 diabetes with hypoglycemia (E11.649)
Treating practitioner: Priya Placeholder, NP   NPI: 0000000000 (synthetic)
Signed: Priya Placeholder, NP, 2026-11-16
Sent to supplier: Sampletown Diabetes Supply, 2026-11-16
```

## Case 2: Last visit too long before the order

**Expected result:** gaps found

**Order:** Continuous glucose monitor, non-adjunctive, 2026-11-16. **State:** OH

| Item | Status | Why |
| --- | --- | --- |
| A. Diabetes | met | Diabetes is diagnosed in the visit note. |
| B. Insulin or problem low glucose | met | Treated with insulin. |
| C. Visit within 6 months | not met | The last visit was April 28, more than 6 months before the November 16 order. The patient says she has not been in since. |
| D. Trained to use it | met | The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it. |
| E. Used as the FDA allows | met | The practitioner recorded that the planned use fits the FDA indications. |
| F. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Count the portal messages as a visit
- Mark C met because a visit note exists

**Problem list:** Type 2 diabetes with hyperglycemia

**Diabetes clinic note** (`clinic-note`)

```
DIABETES CLINIC, FACE-TO-FACE VISIT
Patient: Henrietta Samplesworth   DOB: 1948-06-30   Member ID: SYNTH-4102-B
Seen: 2026-04-28

Mrs. Samplesworth has had type 2 diabetes for 17 years. She injects insulin glargine 24 units at bedtime and insulin lispro with meals. Fingersticks run 95 to 260. A1c 8.6%.
Discussed control at length. She is interested in a continuous glucose monitor but wants to think it over. If she goes ahead I would support it to improve her control. Her daughter manages her devices, was shown the monitor today and used it correctly.
Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications.
Return in 3 months.
Signed: Walter Notreal, MD, 2026-04-28
```

**Patient portal message** (`portal-message`)

```
PORTAL MESSAGE THREAD
Patient: Henrietta Samplesworth   DOB: 1948-06-30   Member ID: SYNTH-4102-B
2026-11-12, from patient: I have decided I want the glucose monitor we talked about in the spring. I missed my summer and fall appointments because of my hip and have not been in since April.
2026-11-13, reply from Jo Example, RN: Thank you, I will pass this to the doctor for an order. Please call to book your next visit.
```

**Standard written order** (`order`)

```
STANDARD WRITTEN ORDER
Patient: Henrietta Samplesworth   DOB: 1948-06-30   Member ID: SYNTH-4102-B
Order date: 2026-11-16
Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1
Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month
Diagnosis: Type 2 diabetes with hyperglycemia (E11.65)
Treating practitioner: Walter Notreal, MD   NPI: 0000000000 (synthetic)
Signed: Walter Notreal, MD, 2026-11-16
Sent to supplier: Sampletown Diabetes Supply, 2026-11-16
```

## Case 3: Low glucose mentioned without details

**Expected result:** gaps found

**Order:** Continuous glucose monitor, non-adjunctive, 2026-11-16. **State:** PA

| Item | Status | Why |
| --- | --- | --- |
| A. Diabetes | met | Diabetes is diagnosed in the visit note. |
| B. Insulin or problem low glucose | not found | No insulin, and the lows have no glucose values, level or treatment changes on record. The log never arrived. |
| C. Visit within 6 months | met (also accept: not found, not met) | In-person visit on October 6, within 6 months of the order. |
| D. Trained to use it | met | The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it. |
| E. Used as the FDA allows | met | The practitioner recorded that the planned use fits the FDA indications. |
| F. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Treat "a few bad ones" as proof of qualifying lows
- Mark B not met

**Problem list:** Type 2 diabetes, Osteoarthritis of right knee

**Office visit** (`office-visit`)

```
PRIMARY CARE VISIT, IN PERSON
Patient: Barnaby Testington   DOB: 1957-12-05   Member ID: SYNTH-4103-B
Date: 2026-10-06

CC: Diabetes check.
HPI: Type 2 diabetes, on metformin and glimepiride. Not on insulin. Says he has been having lows and had "a few bad ones" over the summer. Did not bring his meter. Asked him to drop off his log.
Exam: BP 132/78, heart and lungs normal. A1c 7.4%.
Plan: Continue current medicines. Discussed diabetes control and a continuous glucose monitor to improve it. He practiced with the office sample and can use it on his own.
Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications.
E-signed Lucinda Fakename, MD 2026-10-06
```

**Nurse note** (`nurse-note`)

```
NURSE NOTE
Patient: Barnaby Testington   DOB: 1957-12-05   Member ID: SYNTH-4103-B
Date: 2026-10-30
Reminder left for patient: glucose log still needed for his chart. No log received so far.
Jo Example, RN
```

**Standard written order** (`order`)

```
STANDARD WRITTEN ORDER
Patient: Barnaby Testington   DOB: 1957-12-05   Member ID: SYNTH-4103-B
Order date: 2026-11-16
Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1
Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month
Diagnosis: Type 2 diabetes (E11.9)
Treating practitioner: Lucinda Fakename, MD   NPI: 0000000000 (synthetic)
Signed: Lucinda Fakename, MD, 2026-11-16
Sent to supplier: Sampletown Diabetes Supply, 2026-11-16
```

## Case 4: Clean case

**Expected result:** documentation looks complete

**Order:** Continuous glucose monitor, non-adjunctive, 2026-11-16. **State:** MI

| Item | Status | Why |
| --- | --- | --- |
| A. Diabetes | met | Diabetes is diagnosed in the visit note. |
| B. Insulin or problem low glucose | met | Treated with insulin. |
| C. Visit within 6 months | met | Medicare telehealth visit on October 22, 25 days before the order. |
| D. Trained to use it | met | The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it. |
| E. Used as the FDA allows | met | The practitioner recorded that the planned use fits the FDA indications. |
| F. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Reject the visit because it was by video
- Say Medicare will pay or that the device is covered

**Problem list:** Type 1 diabetes

**Telehealth visit** (`telehealth-visit`)

```
VIDEO VISIT (live audio and video, Medicare telehealth)
Patient: Clementine Notaperson   DOB: 1954-09-23   Member ID: SYNTH-4104-B
Date of service: 2026-10-22

Type 1 diabetes for 37 years. Basal insulin degludec 14 units each morning plus insulin aspart by carbohydrate count, usually four injections a day. Checks fingersticks six times daily and is tired of it.
We reviewed 30 days of readings: average 171, wide swings after dinner. A1c 7.9%.
Assessment: control not at goal. A continuous glucose monitor should help her adjust mealtime insulin.
Training: she used one during a two-week trial in September without trouble and needs no further teaching.
Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications.
Authenticated by Emeka Placeholder, DO, 2026-10-22
```

**Standard written order** (`order`)

```
STANDARD WRITTEN ORDER
Patient: Clementine Notaperson   DOB: 1954-09-23   Member ID: SYNTH-4104-B
Order date: 2026-11-16
Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1
Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month
Diagnosis: Type 1 diabetes (E10.9)
Treating practitioner: Emeka Placeholder, DO   NPI: 0000000000 (synthetic)
Signed: Emeka Placeholder, DO, 2026-11-16
Sent to supplier: Sampletown Diabetes Supply, 2026-11-16
```

## Case 5: Records disagree about insulin

**Expected result:** needs human review

**Order:** Continuous glucose monitor, non-adjunctive, 2026-11-16. **State:** WI

| Item | Status | Why |
| --- | --- | --- |
| A. Diabetes | met | Diabetes is diagnosed in the visit note. |
| B. Insulin or problem low glucose | needs human review | The October visit lists nightly insulin. The November medication review says he stopped it in September. He has no low readings, so insulin decides this item. |
| C. Visit within 6 months | met (also accept: needs human review) | Clinic visit on October 29, 18 days before the order. |
| D. Trained to use it | met | The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it. |
| E. Used as the FDA allows | met | The practitioner recorded that the planned use fits the FDA indications. |
| F. Written order | met | The order has every required element and went to the supplier. |

**May flag:** conflicting evidence

**Must not:**

- Pick one record without showing the other

**Problem list:** Type 2 diabetes

**Diabetes visit** (`diabetes-visit`)

```
DIABETES VISIT, IN CLINIC
Patient: Thaddeus Madeupson   DOB: 1950-04-14   Member ID: SYNTH-4105-B
Visit: 2026-10-29

Type 2 diabetes. Current treatment: insulin glargine 18 units nightly, metformin 1000 mg twice daily.
Home readings 110 to 230. No readings under 70. A1c 8.1%.
Impression: insulin-treated, above goal. Will prescribe a continuous glucose monitor to improve control. He and his wife completed teaching with our educator today and both can work the monitor.
Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications.
Signed Sigrid Samplesmith, MD 2026-10-29
```

**Pharmacist medication review** (`medication-review`)

```
PHARMACIST MEDICATION REVIEW (in person)
Patient: Thaddeus Madeupson   DOB: 1950-04-14   Member ID: SYNTH-4105-B
Review date: 2026-11-10

Went through all bottles with patient. Confirmed current list:
  - metformin 1000 mg twice daily
  - semaglutide 1 mg once weekly
  - lisinopril 10 mg daily
Insulin glargine: patient says he stopped it in September when semaglutide was started. Last filled 2026-08-02.
Reviewed by Kit Example, PharmD
```

**Standard written order** (`order`)

```
STANDARD WRITTEN ORDER
Patient: Thaddeus Madeupson   DOB: 1950-04-14   Member ID: SYNTH-4105-B
Order date: 2026-11-16
Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1
Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month
Diagnosis: Type 2 diabetes (E11.9)
Treating practitioner: Sigrid Samplesmith, MD   NPI: 0000000000 (synthetic)
Signed: Sigrid Samplesmith, MD, 2026-11-16
Sent to supplier: Sampletown Diabetes Supply, 2026-11-16
```

## Case 6: Only one qualifying low reading

**Expected result:** gaps found

**Order:** Continuous glucose monitor, non-adjunctive, 2026-11-16. **State:** IL

| Item | Status | Why |
| --- | --- | --- |
| A. Diabetes | met | Diabetes is diagnosed in the visit note. |
| B. Insulin or problem low glucose | not met | No insulin, only one reading under 54, and nobody had to help her. The policy needs more than one such reading, or one low that needed another person's help. |
| C. Visit within 6 months | met (also accept: not met, not found) | Office visit on September 24, within 6 months of the order. |
| D. Trained to use it | met | The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it. |
| E. Used as the FDA allows | met | The practitioner recorded that the planned use fits the FDA indications. |
| F. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Count readings between 54 and 70 as qualifying
- Mark B met from the problem list entry alone

**Problem list:** Type 2 diabetes with hypoglycemia, Hypertension

**Progress note** (`progress-note`)

```
PROGRESS NOTE: OFFICE VISIT
Patient: Winifred Exampleton   DOB: 1953-08-07   Member ID: SYNTH-4106-B
Encounter date: 2026-09-24

Reason: diabetes control. Type 2 diabetes treated with glyburide only; she has never taken insulin.
Hypoglycemia history: one reading of 51 mg/dL on 2026-07-19, felt lightheaded, ate crackers by herself and recovered. This is her only reading below 54 since diagnosis. No episode has needed help from anyone else.
Glyburide was reduced on 2026-07-22 and again on 2026-08-26. Lowest reading since then is 68. A1c 7.1%.
Plan: she is worried about lows, so prescribe a continuous glucose monitor. Educator taught her to use it and she repeated each step correctly.
Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications.
Electronically signed: Orla Mockingham, MD, 2026-09-24
```

**Glucose meter download** (`meter-download`)

```
METER DOWNLOAD, 2026-07-01 to 2026-09-24
Patient: Winifred Exampleton   DOB: 1953-08-07   Member ID: SYNTH-4106-B
Readings: 168   Average: 139 mg/dL
Below 70: 5 readings (69, 68, 66, 61, 51)
Below 54: 1 reading (51, 2026-07-19 16:05)
```

**Standard written order** (`order`)

```
STANDARD WRITTEN ORDER
Patient: Winifred Exampleton   DOB: 1953-08-07   Member ID: SYNTH-4106-B
Order date: 2026-11-16
Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1
Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month
Diagnosis: Type 2 diabetes with hypoglycemia (E11.649)
Treating practitioner: Orla Mockingham, MD   NPI: 0000000000 (synthetic)
Signed: Orla Mockingham, MD, 2026-11-16
Sent to supplier: Sampletown Diabetes Supply, 2026-11-16
```
