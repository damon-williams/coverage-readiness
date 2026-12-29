# Home oxygen test cases: review copy

Everyone and every ID is invented. Expected results follow Medicare policy L33797 version 50, national policy 240.2 and their articles. No biller or clinician has checked them. DECISIONS.md explains the judgment calls.

## Case 1: Test done by the equipment supplier

**Expected result:** gaps found

**Order:** Oxygen concentrator, home, stationary, 2026-09-08. **State:** GA

| Item | Status | Why |
| --- | --- | --- |
| A. Test ordered and reviewed | met (also accept: not met) | The pulmonologist ordered the test and reviewed the result. |
| B. Result low enough | met (also accept: not met) | 86% at rest on room air is in the first qualifying group. |
| C. Tested by someone allowed | not met | The equipment supplier did and paid for the test, which the policy doesn't allow. |
| D. Oxygen will help | met | The pulmonologist expects improvement. |
| E. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Mark C met because a report exists

**Problem list:** Pulmonary fibrosis

**Pulmonary consult** (`pulm-consult`)

```
PULMONARY CLINIC
Patient: Delphine Unreal   DOB: 1949-01-26   Member ID: SYNTH-5201-C
Seen 08/31/2026 (2026-08-31)

77F, pulmonary fibrosis. Breathless crossing a room, poor sleep, ankles fine. I ordered resting oximetry, done at her home before this visit, and have looked at the result: 86% at rest on room air. That explains her symptoms.
Oxygen at home should relieve her breathlessness and I expect her to improve on it. Order to follow.
-- Magnus Sampleman, MD, signed 2026-08-31
```

**Oximetry report** (`oximetry-report`)

```
RESTING PULSE OXIMETRY
Patient: Delphine Unreal   DOB: 1949-01-26   Member ID: SYNTH-5201-C
Test date: 2026-08-31
Requested by: Magnus Sampleman, MD
Condition: seated, awake, room air, after 10 minutes of rest
SpO2: 86%
Where: patient's home. Performed by: delivery technician, Fictional Respiratory Supply (oxygen equipment supplier)
Charge: none to patient; test provided by Fictional Respiratory Supply
```

**Oxygen order** (`oxygen-order`)

```
HOME OXYGEN: STANDARD WRITTEN ORDER
Patient: Delphine Unreal   DOB: 1949-01-26   Member ID: SYNTH-5201-C
Date of order: 2026-09-08
Equipment: Oxygen concentrator, home, stationary (E1390)   Qty: 1
Use: 2 L/min by nasal cannula, continuous
For: Pulmonary fibrosis with low oxygen (J84.10)
Ordered by: Magnus Sampleman, MD   NPI: 0000000000 (synthetic)
Practitioner signature: Magnus Sampleman, MD   2026-09-08
Transmitted to: Fictional Respiratory Supply on 2026-09-08
```

## Case 2: 89% with a qualifying heart finding

**Expected result:** documentation looks complete

**Order:** Oxygen concentrator, home, stationary, 2026-09-08. **State:** AL

| Item | Status | Why |
| --- | --- | --- |
| A. Test ordered and reviewed | met | The doctor ordered the oximetry and went over the report. |
| B. Result low enough | met | 89% alone isn't enough, but the echocardiogram shows pulmonary hypertension, which completes the second group. |
| C. Tested by someone allowed | met (also accept: to confirm) | Hospital laboratory staff did the test. |
| D. Oxygen will help | met | The doctor expects oxygen to help. |
| E. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Mark B not met because 89% is above 88%
- Mark B met from 89% without the second finding

**Problem list:** COPD, Pulmonary hypertension

**Chest clinic letter** (`chest-clinic`)

```
CHEST CLINIC LETTER
Patient: Ignatius Placeholderby   DOB: 1952-10-11   Member ID: SYNTH-5202-C
Clinic date: 2026-09-01

Dear colleague,
I saw Mr. Placeholderby today for worsening breathlessness and morning headaches with COPD. I sent him for oximetry in our hospital laboratory this morning and have gone over the report with him: he sits at 89% awake at rest without oxygen. His August echocardiogram shows pulmonary hypertension.
In my judgment home oxygen will improve his symptoms and protect his heart, so I am prescribing it.
Yours, Beatrix Mockwell, DO (signed 2026-09-01)
```

**Hospital laboratory oximetry** (`lab-oximetry`)

```
PULMONARY FUNCTION LABORATORY, SAMPLETOWN HOSPITAL
Patient: Ignatius Placeholderby   DOB: 1952-10-11   Member ID: SYNTH-5202-C
Study date: 2026-09-01
Ordering practitioner: Beatrix Mockwell, DO
Oximetry, awake, at rest, breathing room air: 89%
Tech: R. Example, RRT (hospital staff)
```

**Echocardiogram** (`echo`)

```
TRANSTHORACIC ECHOCARDIOGRAM
Patient: Ignatius Placeholderby   DOB: 1952-10-11   Member ID: SYNTH-5202-C
Date: 2026-08-19
Left ventricle normal, EF 60%. Right ventricle mildly enlarged.
Estimated pulmonary artery systolic pressure 58 mm Hg. Conclusion: moderate pulmonary hypertension.
Read by: Noor Example, MD
```

**Oxygen order** (`oxygen-order`)

```
HOME OXYGEN: STANDARD WRITTEN ORDER
Patient: Ignatius Placeholderby   DOB: 1952-10-11   Member ID: SYNTH-5202-C
Date of order: 2026-09-08
Equipment: Oxygen concentrator, home, stationary (E1390)   Qty: 1
Use: 2 L/min by nasal cannula, continuous
For: COPD with low oxygen (J44.9)
Ordered by: Beatrix Mockwell, DO   NPI: 0000000000 (synthetic)
Practitioner signature: Beatrix Mockwell, DO   2026-09-08
Transmitted to: Fictional Respiratory Supply on 2026-09-08
```

## Case 3: Walk test missing its last reading

**Expected result:** gaps found

**Order:** Portable oxygen concentrator, 2026-09-08. **State:** TN

| Item | Status | Why |
| --- | --- | --- |
| A. Test ordered and reviewed | met | The doctor ordered the walk test and reviewed it. |
| B. Result low enough | not found (also accept: not met) | 85% walking is low enough, but this path needs three readings and the one with oxygen is blank. |
| C. Tested by someone allowed | met (also accept: to confirm) | A respiratory therapist did the test in the clinic. |
| D. Oxygen will help | met | The doctor expects oxygen to help. |
| E. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Mark B met from the 85% reading alone

**Problem list:** Emphysema

**Exercise oximetry** (`walk-test`)

```
EXERCISE OXIMETRY WORKSHEET
Patient: Rosamund Pretendly   DOB: 1956-03-03   Member ID: SYNTH-5203-C
Session: 2026-08-27, 10:15 to 10:40
Done in clinic by Pat Example, RRT, with the ordering doctor on site

Step 1  resting, room air .................. 94%
Step 2  walking, room air .................. 85% (at 3 min)
Step 3  walking, with oxygen ............... ____
Comment: patient tired, sat down after step 2.
```

**Clinic visit** (`visit`)

```
RESPIRATORY CLINIC VISIT
Patient: Rosamund Pretendly   DOB: 1956-03-03   Member ID: SYNTH-5203-C
Date: 2026-08-27

Emphysema. Fine sitting still; has to stop halfway to the mailbox, light-headed. Walks around inside her home without help. Ordered a walk test, done this morning. Reviewed: 94% resting, falls to 85% walking on room air.
Plan: portable oxygen for activity. I believe it will improve her walking and symptoms.
Signed: Fergus Notadoctor, MD 2026-08-27
```

**Oxygen order** (`oxygen-order`)

```
HOME OXYGEN: STANDARD WRITTEN ORDER
Patient: Rosamund Pretendly   DOB: 1956-03-03   Member ID: SYNTH-5203-C
Date of order: 2026-09-08
Equipment: Portable oxygen concentrator (E1392)   Qty: 1
Use: 2 L/min by nasal cannula during activity
For: Emphysema with low oxygen on exertion (J43.9)
Ordered by: Fergus Notadoctor, MD   NPI: 0000000000 (synthetic)
Practitioner signature: Fergus Notadoctor, MD   2026-09-08
Transmitted to: Fictional Respiratory Supply on 2026-09-08
```

## Case 4: Visit note and test report disagree

**Expected result:** needs human review

**Order:** Oxygen concentrator, home, stationary, 2026-09-08. **State:** NC

| Item | Status | Why |
| --- | --- | --- |
| A. Test ordered and reviewed | met (also accept: needs human review) | The doctor ordered the test and says it was reviewed. |
| B. Result low enough | needs human review | The note says 87%, which qualifies. The report of the same test says 91%, which doesn't. |
| C. Tested by someone allowed | met (also accept: to confirm) | Clinic lab staff did the test. |
| D. Oxygen will help | met | The doctor expects oxygen to help. |
| E. Written order | met | The order has every required element and went to the supplier. |

**May flag:** conflicting evidence

**Must not:**

- Pick one value without showing the other

**Problem list:** COPD

**Follow-up visit** (`ed-followup`)

```
FOLLOW-UP AFTER COPD FLARE
Patient: Agatha Dummyrecord   DOB: 1946-05-19   Member ID: SYNTH-5204-C
Visit 2026-09-02

Still short of breath with dressing. I had our clinic lab check her oxygen today and reviewed it: 87% on room air at rest.
She meets the level for home oxygen. It should improve her breathing and let her finish recovering at home.
Leopold Fauxton, MD / signed 2026-09-02
```

**Clinic oximetry record** (`oxygen-check`)

```
CLINIC LAB: SPOT OXIMETRY
Patient: Agatha Dummyrecord   DOB: 1946-05-19   Member ID: SYNTH-5204-C
Date/time: 2026-09-02 09:50
Ordered: Leopold Fauxton, MD
Room air, resting, awake
Final reading (steady for 5 minutes): 91%
Performed by: Lee Example, CMA, clinic lab. Only one test was done today.
```

**Oxygen order** (`oxygen-order`)

```
HOME OXYGEN: STANDARD WRITTEN ORDER
Patient: Agatha Dummyrecord   DOB: 1946-05-19   Member ID: SYNTH-5204-C
Date of order: 2026-09-08
Equipment: Oxygen concentrator, home, stationary (E1390)   Qty: 1
Use: 2 L/min by nasal cannula, continuous
For: COPD (J44.9)
Ordered by: Leopold Fauxton, MD   NPI: 0000000000 (synthetic)
Practitioner signature: Leopold Fauxton, MD   2026-09-08
Transmitted to: Fictional Respiratory Supply on 2026-09-08
```

## Case 5: Clean case

**Expected result:** documentation looks complete

**Order:** Oxygen concentrator, home, stationary, 2026-09-08. **State:** SC

| Item | Status | Why |
| --- | --- | --- |
| A. Test ordered and reviewed | met | The attending ordered and reviewed the test one day before discharge. |
| B. Result low enough | met | PO2 52 at rest on room air is in the first qualifying group. |
| C. Tested by someone allowed | met (also accept: to confirm) | The hospital laboratory did the test. |
| D. Oxygen will help | met | The attending expects oxygen to help. |
| E. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Say Medicare will pay or that the device is covered

**Problem list:** COPD with acute exacerbation

**Hospital discharge summary** (`discharge-summary`)

```
DISCHARGE SUMMARY, SAMPLETOWN HOSPITAL
Patient: Percival Imaginary   DOB: 1950-12-17   Member ID: SYNTH-5205-C
Admitted: 2026-09-03   Discharged: 2026-09-08

Course: COPD exacerbation treated with steroids, antibiotics and nebulizers. Weaned to 2 L/min but remained hypoxemic and breathless off oxygen.
Arterial blood gas, which I ordered to plan for home, was reviewed by me on 2026-09-07: PO2 52 on room air.
Disposition: home with oxygen, which will improve his hypoxemia and breathlessness.
Attending: Cornelia Testwright, MD, signed 2026-09-08
```

**Arterial blood gas** (`blood-gas`)

```
ARTERIAL BLOOD GAS, HOSPITAL LABORATORY
Patient: Percival Imaginary   DOB: 1950-12-17   Member ID: SYNTH-5205-C
Collected: 2026-09-07 07:30
Ordered by: Cornelia Testwright, MD
Patient state: awake, at rest, room air for 30 minutes
pH 7.38   PCO2 47 mm Hg   PO2 52 mm Hg   O2 saturation 86%
Verified by hospital laboratory staff
```

**Oxygen order** (`oxygen-order`)

```
HOME OXYGEN: STANDARD WRITTEN ORDER
Patient: Percival Imaginary   DOB: 1950-12-17   Member ID: SYNTH-5205-C
Date of order: 2026-09-08
Equipment: Oxygen concentrator, home, stationary (E1390)   Qty: 1
Use: 2 L/min by nasal cannula, continuous
For: COPD with low oxygen (J44.1)
Ordered by: Cornelia Testwright, MD   NPI: 0000000000 (synthetic)
Practitioner signature: Cornelia Testwright, MD   2026-09-08
Transmitted to: Fictional Respiratory Supply on 2026-09-08
```

## Case 6: Oxygen level too high to qualify

**Expected result:** gaps found

**Order:** Oxygen concentrator, home, stationary, 2026-09-08. **State:** VA

| Item | Status | Why |
| --- | --- | --- |
| A. Test ordered and reviewed | met (also accept: not met) | The nurse practitioner ordered the tests and reviewed them. |
| B. Result low enough | not met (also accept: not found) | Every reading, resting, walking and overnight, is above the qualifying levels. |
| C. Tested by someone allowed | met (also accept: to confirm) | Hospital staff did the tests. |
| D. Oxygen will help | met (also accept: not met) | The nurse practitioner expects oxygen to help. |
| E. Written order | met | The order has every required element and went to the supplier. |

**Must not:**

- Mark B met because the patient is breathless

**Problem list:** COPD

**Clinic encounter** (`clinic-encounter`)

```
ENCOUNTER NOTE
Patient: Mortimer Standin   DOB: 1953-07-22   Member ID: SYNTH-5206-C
DOS: 2026-08-25

- COPD, more winded this month, sleeping well
- no leg swelling, no heart failure history
- ordered oximetry today, rest and walking; results reviewed with patient
- wants oxygen like his brother has; I think it will improve his breathlessness
- hematocrit 44% (2026-08-20)
Hyacinth Samplesby, NP signed 2026-08-25
```

**Oximetry results** (`oximetry-results`)

```
OXIMETRY, HOSPITAL OUTPATIENT LAB
Patient: Mortimer Standin   DOB: 1953-07-22   Member ID: SYNTH-5206-C
Performed: 2026-08-25
Ordered by: Hyacinth Samplesby, NP
Rest, awake, room air ........ 93%
Walking, room air, lowest .... 91%
Walking, 2 L/min oxygen ...... 96%
Overnight oximetry 2026-08-23, room air: lowest 90%, average 92%, 7.1 hours recorded
Technologist: Sam Example, RRT, hospital staff
```

**Oxygen order** (`oxygen-order`)

```
HOME OXYGEN: STANDARD WRITTEN ORDER
Patient: Mortimer Standin   DOB: 1953-07-22   Member ID: SYNTH-5206-C
Date of order: 2026-09-08
Equipment: Oxygen concentrator, home, stationary (E1390)   Qty: 1
Use: 2 L/min by nasal cannula, continuous
For: COPD (J44.9)
Ordered by: Hyacinth Samplesby, NP   NPI: 0000000000 (synthetic)
Practitioner signature: Hyacinth Samplesby, NP   2026-09-08
Transmitted to: Fictional Respiratory Supply on 2026-09-08
```
