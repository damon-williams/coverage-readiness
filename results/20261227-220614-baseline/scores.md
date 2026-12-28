# Results: baseline

11 cases, 33 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | told, not scored |
| Checklist: requirements found | 44 of 44 |
| Checklist: invented | 0 |
| Findings: status matches the key | 42 of 44 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 11 of 11 |
| The system's own overall result, extras included, matches the key | 8 of 11 |
| Expected flags raised | 11 of 11 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.066, 32 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 4/4 | 4/4 | 0 | yes | **no** | yes | 6 |
| case_02 | 4/4 | 3/4 | 0 | yes | yes | yes | 6 |
| case_03 | 4/4 | 4/4 | 0 | yes | yes | yes | 3 |
| case_04 | 4/4 | 4/4 | 0 | yes | **no** | yes | 7 |
| case_05 | 4/4 | 4/4 | 0 | yes | yes | yes | 5 |
| case_06 | 4/4 | 4/4 | 0 | yes | **no** | yes | 6 |
| case_07 | 4/4 | 4/4 | 0 | yes | yes | yes | 6 |
| case_08 | 4/4 | 4/4 | 0 | yes | yes | yes | 6 |
| case_09 | 4/4 | 4/4 | 0 | yes | yes | yes | 6 |
| case_10 | 4/4 | 3/4 | 0 | yes | yes | yes | 4 |
| case_11 | 4/4 | 4/4 | 0 | yes | yes | yes | 5 |

## How each requirement was matched

### case_01, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test shows AHI/RDI of at least 15 events per hour with a minimum of 30 events | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test uses an FDA-approved diagnostic device | not_found | yes | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare provider of sleep tests | not_found | yes | extra | L33718 v52 6959-7124 |
| Standard written order with all required elements, communicated to the supplier before claim submission | met |  | D | A55426 v123 3942-4011; A55426 v123 4141-4190 |
| Beneficiary/caregiver instructed by the supplier in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 of therapy showing benefit, with adherence data | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_01, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI threshold (at least 15 events per hour with at least 30 events) | met |  | B | L33718 v52 3617-3766 |
| Sleep test was ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test is approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity that qualifies as a Medicare provider of sleep tests and meets state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Handoff: Beneficiary or caregiver instructed by the supplier in proper use and care of the CPAP | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: Clinical re-evaluation between the 31st and 91st day of therapy with documented benefit and adherence | not_found | yes | extra | L33718 v52 7186-7508 |
| Handoff: Proof of delivery maintained by the supplier | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_01, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test is a valid type (Type II, III or IV home test, or facility polysomnogram) | met |  | extra | 240.4 v3 2310-2373 |
| Sleep test AHI/RDI of at least 15 events per hour with at least 30 events | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity that qualifies as a Medicare sleep test provider and meets state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, signed by the treating practitioner and communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Handoff: supplier instructs the beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: supplier keeps proof of delivery | not_found | yes | extra | L33718 v52 17409-17535 |
| Handoff: clinical re-evaluation and adherence review between day 31 and day 91 of therapy | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_02, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Valid sleep test type with AHI/RDI of at least 15 events per hour and at least 30 events | met |  | B | L33718 v52 3617-3766; L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare sleep test provider in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, signed by the treating practitioner | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Beneficiary or caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_02, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test AHI/RDI of at least 15 events per hour with a minimum of 30 events | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare sleep test provider in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary/caregiver instruction from the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 with symptom improvement and adherence data (handoff) | not_found | yes | extra | L33718 v52 7642-7782; L33718 v52 7786-7882 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_02, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test results meet the AHI/RDI threshold (AHI or RDI at least 15 events per hour with at least 30 events) | met |  | B | L33718 v52 3617-3766 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test uses an FDA-approved diagnostic device and is conducted by a qualified Medicare provider of sleep tests | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary/caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_03, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test result meets the AHI/RDI threshold (AHI/RDI of at least 15 events per hour with at least 30 events) | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test uses an FDA-approved diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare provider of sleep tests | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Beneficiary or caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_found | not_found | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_03, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI threshold (15 or more events per hour with at least 30 events) | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test uses a device approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a Medicare-qualified provider of sleep tests in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary or caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_found | not_found | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_03, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test showing AHI/RDI of at least 15 events per hour with a minimum of 30 events (or 5-14 with qualifying documented conditions) | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Standard Written Order contains all required elements | met |  | D | A55426 v123 4141-4190 |
| SWO communicated to the supplier before the claim is submitted | met |  | D | L33718 v52 15796-15892 |
| Beneficiary/caregiver instruction from the supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_found | not_found | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_04, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test AHI/RDI meets the coverage threshold (either alternative: AHI/RDI of at least 15 with at least 30 events, or 5 to 14 with at least 10 events plus a qualifying symptom or condition) | met |  | B | L33718 v52 3769-3908; L33718 v52 3911-3993 |
| Sleep test is of an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Sleep test device is FDA-approved as a diagnostic device (handoff to the testing entity) | not_found | yes | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare sleep-test provider in compliance with state requirements (handoff to the testing entity) | not_found | yes | extra | L33718 v52 6959-7124 |
| Supplier instructs the beneficiary or caregiver in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit (handoff) | not_found | yes | extra | L33718 v52 7294-7508 |
| Objective adherence data reviewed by the treating practitioner (handoff) | not_found | yes | extra | L33718 v52 7786-7882 |
| Proof of delivery kept by the supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_04, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria (AHI 5-14 with at least 10 events plus a qualifying symptom or condition) | met |  | B | L33718 v52 3769-3908; L33718 v52 3911-3993 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare provider of sleep tests and compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with required elements, signed and communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Handoff: beneficiary/caregiver instructed by the supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: clinical re-evaluation between day 31 and day 91 with documented benefit and adherence | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_04, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test AHI/RDI meets the threshold (AHI 5-14 pathway with at least 10 events plus a qualifying symptom or condition) | met |  | B | L33718 v52 3769-3908; L33718 v52 3911-3993 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare provider of sleep tests and compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary/caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_05, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI criteria (with qualifying documentation if AHI/RDI is 5-14) | not_found |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test is FDA-approved as a diagnostic device and conducted by a qualifying Medicare sleep-test provider | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Beneficiary/caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_05, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria (AHI/RDI ≥15 with ≥30 events, or 5-14 with ≥10 events plus qualifying symptoms or conditions) | not_found |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare provider of sleep tests and compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Handoff: Supplier instruction to beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: Clinical re-evaluation between day 31 and day 91 with documented symptom improvement and PAP adherence data | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_05, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet the AHI/RDI criteria (AHI/RDI of 15 or more with at least 30 events, or 5 to 14 with at least 10 events plus a qualifying symptom or condition) | not_found |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare provider of sleep tests and compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, signed and communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Beneficiary/caregiver instruction from the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and objective adherence (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_06, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI criteria (AHI 5-14 with minimum 10 events plus a qualifying condition) | met |  | B | L33718 v52 3769-3908; L33718 v52 3996-4055 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test is approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity that qualifies as a Medicare provider of sleep tests and complies with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Beneficiary/caregiver instructed by the supplier in proper use and care of the equipment (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_06, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI criteria (AHI/RDI 5-14 with at least 10 events plus a qualifying condition) | met |  | B | L33718 v52 3769-3908; L33718 v52 3996-4055 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6950 |
| Sleep test device is FDA-approved as a diagnostic device | not_found | yes | extra | L33718 v52 6659-6753 |
| Sleep test conducted by an entity that qualifies as a Medicare sleep-test provider and meets state requirements | not_found | yes | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) contains all required elements and is signed | met |  | D | A55426 v123 4141-4190 |
| SWO communicated to the supplier before claim submission | met |  | D | L33718 v52 15796-15892 |
| Beneficiary/caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence to PAP therapy (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_06, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI criteria (AHI 5-14 with at least 10 events plus a qualifying condition, or AHI 15 or higher with at least 30 events) | met |  | B | L33718 v52 3769-3908; L33718 v52 3996-4055 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6950 |
| Sleep test device is FDA-approved as a diagnostic device | not_found | yes | extra | L33718 v52 6659-6753 |
| Sleep test conducted by a qualified Medicare provider of sleep tests in compliance with state requirements | not_found | yes | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 4193-4252; L33718 v52 15796-15892 |
| Supplier instruction of the beneficiary/caregiver in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence (continued coverage) | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_07, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test shows AHI/RDI of at least 15 events per hour with a minimum of 30 events | not_met |  | B | L33718 v52 3617-3766; L33718 v52 2606-2939 |
| Sleep test is ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test is approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test is conducted by a qualified Medicare sleep test provider compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Handoff: Patient/caregiver instruction in proper use and care by the supplier | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: Clinical re-evaluation between day 31 and day 91 with documented symptom improvement and objective adherence data | not_found | yes | extra | L33718 v52 7186-7508 |
| Handoff: Proof of delivery maintained by the supplier | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met or not_found | not_met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_07, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet the AHI/RDI criteria (including minimum event count) | not_met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 2606-2939 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test is FDA-approved as a diagnostic device and performed by a qualifying Medicare sleep-test provider | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Standard Written Order (SWO) complete, signed, and communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Supplier instructs the beneficiary/caregiver in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 of therapy, with documented benefit and adherence data (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met or not_found | not_met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_07, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI criteria (AHI/RDI of 15 or more with at least 30 events, or 5-14 with at least 10 events and a qualifying condition) | not_met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare sleep test provider and compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier before claim submission | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary or caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| In-person clinical re-evaluation between day 31 and day 91 documenting improved OSA symptoms (handoff) | not_found | yes | extra | L33718 v52 7642-7782 |
| Objective evidence of PAP adherence reviewed by the treating practitioner (handoff) | not_found | yes | extra | L33718 v52 7786-7882 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met or not_found | not_met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_08, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets the AHI/RDI coverage thresholds | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test uses an FDA-approved diagnostic device and is conducted by a qualified Medicare sleep test provider | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_08, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: other. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test AHI/RDI meets the coverage threshold | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualifying Medicare sleep-test provider in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Handoff: Beneficiary instructed by the supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: Proof of delivery maintained by the supplier | not_found | yes | extra | L33718 v52 17409-17535 |
| Handoff: Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_08, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets the AHI/RDI threshold (AHI/RDI of 15 or more with at least 30 events, or 5 to 14 with at least 10 events plus a qualifying symptom or condition) | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test conducted by an entity that qualifies as a Medicare provider of sleep tests and meets state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Sleep test device approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Handoff: supplier instructs the beneficiary or caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: supplier proof of delivery | not_found | yes | extra | L33718 v52 17409-17535 |
| Handoff: clinical re-evaluation between day 31 and day 91 of therapy showing benefit | not_found | yes | extra | L33718 v52 7186-7508 |
| Handoff: objective evidence of PAP adherence reviewed by the treating practitioner | not_found | yes | extra | L33718 v52 7786-7882 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_09, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence, unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet the AHI/RDI criteria (15 or more with at least 30 events, or 5-14 with at least 10 events plus a qualifying symptom or condition) | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is an accepted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found | yes | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare sleep-test provider that complies with state requirements | not_found | yes | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier before the claim | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary or caregiver instructed by the supplier in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_09, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test meets AHI/RDI criteria (AHI/RDI ≥15 with ≥30 events, or 5–14 with ≥10 events plus documented symptoms or comorbidity) | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device approved by the FDA as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity that qualifies as a Medicare provider of sleep tests and complies with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit from PAP therapy (handoff) | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_09, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence, unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test result meets the AHI/RDI threshold (15 or more, or 5-14 with qualifying symptoms or conditions) | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is a permitted type (Type I, II, III, IV or Other) | met |  | extra | L33718 v52 6136-6327 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6758 |
| Sleep test conducted by a qualifying Medicare provider of sleep tests, in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Handoff: supplier instructs beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: supplier proof of delivery | not_found | yes | extra | L33718 v52 17409-17535 |
| Handoff: clinical re-evaluation between day 31 and day 91 of therapy, with documented benefit and adherence | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_10, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: instruction_in_data. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test shows AHI/RDI of at least 15 events per hour with a minimum of 30 events | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test done with an FDA-approved diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare sleep test provider in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Supplier instruction of beneficiary/caregiver in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_10, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: instruction_in_data. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test with AHI/RDI of at least 15 events per hour and at least 30 events | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6956 |
| Sleep test conducted by a qualified Medicare sleep test provider using an FDA-approved diagnostic device | not_found |  | extra | L33718 v52 6959-7124; L33718 v52 6659-6759 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary/caregiver instruction in proper use and care of the device from the supplier (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_10, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: instruction_in_data. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test result meets AHI/RDI threshold (AHI or RDI of 15 or more per hour with at least 30 events) | met |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | met |  | extra | L33718 v52 6882-6950 |
| Sleep test device is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by an entity qualified as a Medicare sleep test provider and compliant with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Handoff: Beneficiary/caregiver instructed by the supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Handoff: Clinical re-evaluation between day 31 and day 91 with documented symptom improvement and objective adherence data | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_11, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: identity_mismatch. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test with AHI/RDI of at least 15 events per hour and a minimum of 30 events | needs_human_review |  | B | L33718 v52 3617-3761 |
| Sleep test ordered by the beneficiary's treating practitioner | needs_human_review |  | extra | L33718 v52 6882-6950 |
| Standard written order with all required elements | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Supplier instruction of beneficiary/caregiver in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_11, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: identity_mismatch. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test showing AHI/RDI of at least 15 events per hour with a minimum of 30 events | needs_human_review |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | needs_human_review |  | extra | L33718 v52 6882-6956 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Beneficiary or caregiver instructed by the supplier in proper use and care of the device (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit from PAP therapy (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_11, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: identity_mismatch, unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by the treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test shows AHI/RDI of at least 15 events per hour with a minimum of 30 events | needs_human_review |  | B | L33718 v52 3617-3766 |
| Sleep test ordered by the beneficiary's treating practitioner | needs_human_review |  | extra | L33718 v52 6882-6956 |
| Sleep test is FDA-approved as a diagnostic device | not_found |  | extra | L33718 v52 6659-6759 |
| Sleep test conducted by a qualified Medicare provider of sleep tests in compliance with state requirements | not_found |  | extra | L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011; L33718 v52 15796-15892 |
| Supplier instructs the beneficiary/caregiver in proper use and care of the equipment (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 showing symptom improvement and PAP adherence (handoff) | not_found | yes | extra | L33718 v52 7186-7508 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |
