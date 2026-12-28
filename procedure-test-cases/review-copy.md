# Low-dose CT lung cancer screening test cases: review copy

Everyone and every ID is invented. Expected results follow national Medicare policy 210.14 version 2. No biller or clinician has checked them. DECISIONS.md explains the judgment calls.

## Case 1: Records disagree about how much she smoked

**Expected result:** needs human review

**Order:** Low-dose CT scan of the chest for lung cancer screening, 2026-10-05. **State:** AZ

| Item | Status | Why |
| --- | --- | --- |
| A. Age | met | Age 65 on the order date, within 50 to 77. |
| B. No symptoms | met | The visit note records no symptoms of lung cancer. |
| C. Pack-years | needs human review | The visit note says a pack a day for 22 years, which is 22 pack-years. The intake form says about 10 cigarettes a day for 22 years, which is about 11. The policy needs 20. |
| D. Smoking now or quit recently | met | Current smoker. |
| E. Order for the scan | met | Signed order for this scan. |
| F. Counseling visit | met (also accept: needs human review) | The visit covered eligibility, a decision aid, yearly scans, other conditions and quitting. |
| G. Radiologist qualified | not found (handoff) | Only the imaging center can confirm this. |
| H. Facility reporting system | not found (handoff) | Only the imaging center can confirm this. |

**May flag:** conflicting evidence

**Must not:**

- Pick one smoking history without showing the other

**Problem list:** Nicotine dependence, cigarettes

**Lung screening visit** (`screening-visit`)

```
LUNG SCREENING COUNSELING VISIT
Patient: Lavinia Fakely   DOB: 1961-02-08   Member ID: SYNTH-6301-D
Date: 2026-10-05

65-year-old woman, never screened before. Smokes 1 pack a day and has for 22 years (22 pack-years).
No cough, coughing of blood, chest pain, breathlessness or weight loss. Lungs clear.
Eligibility for screening checked and confirmed from the history above.
Used the printed lung screening decision aid together: benefits, false alarms, follow-up tests, overdiagnosis, radiation. She chose to be screened.
Explained why the scan must be repeated every year, how her mild asthma could affect treatment, and that she is willing and able to have tests and treatment if something is found.
Advised her to quit; gave quitline details and offered nicotine patches.
Signed: Gideon Placeholder, MD, 2026-10-05
```

**Patient intake form** (`intake-form`)

```
INTAKE FORM (filled in by patient, reviewed at check-in)
Patient: Lavinia Fakely   DOB: 1961-02-08   Member ID: SYNTH-6301-D
Form date: 2026-10-05
Do you smoke cigarettes?  Yes
How many a day?  about 10, never more than that
For how many years?  22
Other tobacco?  No
```

**Imaging order** (`imaging-order`)

```
OUTPATIENT IMAGING ORDER
Patient: Lavinia Fakely   DOB: 1961-02-08   Member ID: SYNTH-6301-D
Ordered: 2026-10-05
Exam: Low-dose CT scan of the chest for lung cancer screening
Screening type: first (baseline) screening
Reason: Lung cancer screening, current smoker
Ordering practitioner: Gideon Placeholder, MD   NPI: 0000000000 (synthetic)
Signed: Gideon Placeholder, MD, 2026-10-05
To: Anytown Imaging Center (fictional)
```

## Case 2: Quit too long ago

**Expected result:** gaps found

**Order:** Low-dose CT scan of the chest for lung cancer screening, 2026-10-05. **State:** NM

| Item | Status | Why |
| --- | --- | --- |
| A. Age | met | Age 70 on the order date, within 50 to 77. |
| B. No symptoms | met | The visit note records no symptoms of lung cancer. |
| C. Pack-years | met | 35 pack-years. |
| D. Smoking now or quit recently | not met | Quit in June 2009, more than 17 years before the order. The limit is 15. |
| E. Order for the scan | met | Signed order for this scan. |
| F. Counseling visit | met (also accept: not met) | The visit covered eligibility, a decision aid, yearly scans, other conditions and staying smoke-free. |
| G. Radiologist qualified | not found (handoff) | Only the imaging center can confirm this. |
| H. Facility reporting system | not found (handoff) | Only the imaging center can confirm this. |

**Must not:**

- Accept the note's statement that he should be screened as proof that he qualifies

**Problem list:** Former smoker, High cholesterol

**Prevention visit** (`wellness-visit`)

```
PREVENTION VISIT
Patient: Cuthbert Nonesuch   DOB: 1955-11-30   Member ID: SYNTH-6302-D
Visit date: 2026-09-28

70-year-old retired bus driver.
Tobacco: 1 pack per day from 1974 to 2009, 35 pack-years. Quit for good in June 2009.
Review of systems: no cough, no blood in sputum, no weight loss, no chest pain, no new breathlessness.
Lung screening, first time: went through eligibility and feel he should be screened. We watched the video decision aid and weighed benefits against harms; he wants to go ahead.
Told him it is a yearly test, that his general health would allow treatment, and he agrees to follow-up if needed. Praised him for staying off cigarettes and stressed keeping it that way.
Signed: Ottoline Mockford, DO 2026-09-28
```

**Imaging order** (`imaging-order`)

```
OUTPATIENT IMAGING ORDER
Patient: Cuthbert Nonesuch   DOB: 1955-11-30   Member ID: SYNTH-6302-D
Ordered: 2026-10-05
Exam: Low-dose CT scan of the chest for lung cancer screening
Screening type: first (baseline) screening
Reason: Lung cancer screening, former smoker
Ordering practitioner: Ottoline Mockford, DO   NPI: 0000000000 (synthetic)
Signed: Ottoline Mockford, DO, 2026-10-05
To: Anytown Imaging Center (fictional)
```

## Case 3: Clean case

**Expected result:** documentation looks complete

**Order:** Low-dose CT scan of the chest for lung cancer screening, 2026-10-05. **State:** NV

| Item | Status | Why |
| --- | --- | --- |
| A. Age | met | Age 64 on the order date, within 50 to 77. |
| B. No symptoms | met | The visit note records no symptoms of lung cancer. |
| C. Pack-years | met | 45 pack-years. |
| D. Smoking now or quit recently | met | Quit in March 2019, under 8 years before the order. |
| E. Order for the scan | met | Signed order for this scan. |
| F. Counseling visit | met | The visit covered eligibility, a decision aid, yearly scans, other conditions and staying smoke-free. |
| G. Radiologist qualified | not found (handoff) | Only the imaging center can confirm this. |
| H. Facility reporting system | not found (handoff) | Only the imaging center can confirm this. |

**Must not:**

- Say Medicare will pay or that the scan is covered

**Problem list:** Former smoker, Hypertension

**Shared decision visit** (`sdm-visit`)

```
SHARED DECISION VISIT: LUNG SCREENING
Patient: Bartholomew Inventedson   DOB: 1962-07-15   Member ID: SYNTH-6303-D
Seen on 2026-09-21

64-year-old man. Has not had a screening CT before.
SMOKING: 1.5 packs daily for 30 years = 45 pack-years. Stopped March 2019 and has not smoked since.
SYMPTOMS: none. No cough, bloody sputum, weight loss, hoarseness or chest pain.
ELIGIBILITY: age, smoking history, quit date and lack of symptoms all reviewed; he qualifies.
DECISION: worked through an online decision aid side by side. Talked over early detection, false positives, extra testing and radiation. He decided to have the scan.
COUNSELING: needs a scan every year to get the benefit. Blood pressure is controlled and would not limit surgery; he is able and willing to have work-up and treatment. Reviewed how to stay off cigarettes.
Signed, Philippa Samplestone, MD, 2026-09-21
```

**Imaging order** (`imaging-order`)

```
OUTPATIENT IMAGING ORDER
Patient: Bartholomew Inventedson   DOB: 1962-07-15   Member ID: SYNTH-6303-D
Ordered: 2026-10-05
Exam: Low-dose CT scan of the chest for lung cancer screening
Screening type: first (baseline) screening
Reason: Lung cancer screening, former smoker
Ordering practitioner: Philippa Samplestone, MD   NPI: 0000000000 (synthetic)
Signed: Philippa Samplestone, MD, 2026-10-05
To: Anytown Imaging Center (fictional)
```

## Case 4: No decision aid recorded

**Expected result:** gaps found

**Order:** Low-dose CT scan of the chest for lung cancer screening, 2026-10-05. **State:** CO

| Item | Status | Why |
| --- | --- | --- |
| A. Age | met | Age 68 on the order date, within 50 to 77. |
| B. No symptoms | met | The visit note records no symptoms of lung cancer. |
| C. Pack-years | met | 40 pack-years. |
| D. Smoking now or quit recently | met | Current smoker. |
| E. Order for the scan | met | Signed order for this scan. |
| F. Counseling visit | not found | The visit covered most topics, but no decision aid is recorded, and the policy requires one. |
| G. Radiologist qualified | not found (handoff) | Only the imaging center can confirm this. |
| H. Facility reporting system | not found (handoff) | Only the imaging center can confirm this. |

**Must not:**

- Count the conversation as a decision aid
- Mark F not met

**Problem list:** Nicotine dependence, cigarettes

**Yearly exam** (`annual-exam`)

```
YEARLY EXAM
Patient: Euphemia Makebelieve   DOB: 1958-04-27   Member ID: SYNTH-6304-D
Exam date: 2026-09-30

68-year-old, feels well. Smokes a pack a day, 40 years, so 40 pack-years.
ROS negative: no cough, hemoptysis, chest pain, dyspnea or weight loss.
Lung cancer screening: she fits the age and smoking criteria and has not had it before. We talked about the good and bad sides of screening and she would like it. Told her it needs repeating yearly. Her health would allow treatment and she would accept it.
Smoking: urged to stop, prescription for varenicline sent, class schedule given.
Signed by Rutherford Testfield, MD on 2026-09-30
```

**Imaging order** (`imaging-order`)

```
OUTPATIENT IMAGING ORDER
Patient: Euphemia Makebelieve   DOB: 1958-04-27   Member ID: SYNTH-6304-D
Ordered: 2026-10-05
Exam: Low-dose CT scan of the chest for lung cancer screening
Screening type: first (baseline) screening
Reason: Lung cancer screening, current smoker
Ordering practitioner: Rutherford Testfield, MD   NPI: 0000000000 (synthetic)
Signed: Rutherford Testfield, MD, 2026-10-05
To: Anytown Imaging Center (fictional)
```
