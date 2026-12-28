# Results: agent

11 cases, 33 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | 11 of 11 |
| Checklist: requirements found | 44 of 44 |
| Checklist: invented | 0 |
| Findings: status matches the key | 43 of 44 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 11 of 11 |
| The system's own overall result, extras included, matches the key | 7 of 11 |
| Expected flags raised | 11 of 11 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.283, 87 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 4/4 | 4/4 | 0 | yes | **no** | yes | 2 |
| case_02 | 4/4 | 3/4 | 0 | yes | yes | yes | 2 |
| case_03 | 4/4 | 4/4 | 0 | yes | yes | yes | 2 |
| case_04 | 4/4 | 4/4 | 0 | yes | **no** | yes | 2 |
| case_05 | 4/4 | 4/4 | 0 | yes | yes | yes | 2 |
| case_06 | 4/4 | 4/4 | 0 | yes | **no** | yes | 2 |
| case_07 | 4/4 | 4/4 | 0 | yes | **no** | yes | 3 |
| case_08 | 4/4 | 4/4 | 0 | yes | yes | yes | 2 |
| case_09 | 4/4 | 4/4 | 0 | yes | yes | yes | 1 |
| case_10 | 4/4 | 4/4 | 0 | yes | yes | yes | 2 |
| case_11 | 4/4 | 4/4 | 0 | yes | yes | yes | 3 |

## How each requirement was matched

### case_01, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | D | L33718 v52 15796-15892 |
| In-person clinical evaluation by treating practitioner before the sleep test (Criterion A) | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria (Criterion B) | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid test for diagnosing OSA | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; A52467 v54 1055-1189 |
| Beneficiary instructed by supplier in proper use and care of the device (Criterion C) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage beyond 3 months | not_found | yes | extra | L33718 v52 7294-7508; L33718 v52 7883-8068 |
| Standard Written Order contains all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4964-5056 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI coverage criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test, ordered by treating practitioner and done by a qualified entity | not_found |  | extra | L33718 v52 6462-6658; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence (continued coverage) | not_found | yes | extra | L33718 v52 7186-7508 |
| Standard Written Order (SWO) with all required elements, communicated to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |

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
| Standard Written Order with all required elements | met |  | D | A55426 v123 1490-1625; A55426 v123 4141-4190 |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; A52467 v54 1055-1189 |
| Beneficiary instructed by supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_02, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | not_met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI threshold | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test, ordered by treating practitioner and done by a qualified entity | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; L33718 v52 6136-6327 |
| Beneficiary instructed by supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage beyond three months | not_found | yes | extra | L33718 v52 7294-7508 |
| Standard Written Order with all required elements, sent to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 4928-4961; L33718 v52 15796-15892 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_02, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner prior to the sleep test | not_met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test ordered by treating practitioner | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; A52467 v54 1055-1189 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage beyond three months | not_found | yes | extra | L33718 v52 7294-7508; L33718 v52 7883-8068 |
| Standard written order (SWO) with required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4193-4252; A55426 v123 4886-4925; A55426 v123 4928-4961; A55426 v123 3080-3131 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_02, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test ordered by treating practitioner | not_found |  | extra | L33718 v52 6462-6658; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Beneficiary instructed by supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_found | **no** |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_03, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | D | L33718 v52 15796-15892 |
| In-person clinical evaluation by treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766 |
| Sleep test is a valid qualifying test | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; L33718 v52 6136-6327 |
| Beneficiary instructed by supplier in proper use and care of the CPAP | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (31st–91st day) | not_found | yes | extra | L33718 v52 7186-7508 |
| Standard Written Order contains all required elements | met |  | D | A55426 v123 4141-4190 |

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
| Standard Written Order (SWO) with all required elements, signed by treating practitioner | met |  | D | A55426 v123 1490-1625; A55426 v123 3942-4011 |
| In-person clinical evaluation by treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid test ordered by treating practitioner and done by a qualified entity | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; A52467 v54 1055-1189 |
| Supplier instructs beneficiary in proper use and care of the PAP device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation between day 31 and day 91 documenting benefit and adherence (continued coverage) | not_found | yes | extra | L33718 v52 7186-7508 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | not_found |  | A | L33718 v52 3346-3506 |
| Qualifying sleep test result (AHI/RDI ≥15 with ≥30 events, or 5–14 with ≥10 events and a qualifying condition) | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is valid: ordered by treating practitioner, FDA-approved device, qualified provider | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (31st–91st day) | not_found | yes | extra | L33718 v52 7294-7508; L33718 v52 7883-8068 |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4964-5056 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_found | not_found | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_04, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instructs beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (days 31-91) | not_found | yes | extra | L33718 v52 7294-7508 |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 3080-3132 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_04, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard written order (SWO) with all required elements | met |  | D | A55426 v123 1490-1625; A55426 v123 4141-4190 |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Valid sleep test used to diagnose OSA | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Supplier instruction to beneficiary/caregiver on proper use and care | not_found | yes | C | L33718 v52 4058-4198 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6462-6658; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage beyond three months | not_found | yes | extra | L33718 v52 7294-7508; L33718 v52 7883-8068 |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 3071-3132 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | not_found |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Diagnosis based on a valid sleep test ordered by treating practitioner | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Supplier instructs beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage beyond three months | not_found | yes | extra | L33718 v52 7294-7508 |
| Standard written order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4886-4925 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_05, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 1490-1625; A55426 v123 4141-4190 |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Valid sleep test ordered by treating practitioner and performed by qualified entity | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6882-6956; L33718 v52 6959-7124; L33718 v52 6659-6759 |
| Sleep test results meet AHI/RDI criteria | not_found |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Beneficiary instructed by supplier in proper use and care of equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (31st-91st day) | not_found | yes | extra | L33718 v52 7186-7508 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | not_found |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6328-6461; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instruction of beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Standard written order with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4886-4925 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI coverage criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid test for diagnosing OSA | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; L33718 v52 6136-6327 |
| Beneficiary instructed by supplier in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (31st–91st day) | not_found | yes | extra | L33718 v52 7294-7508 |
| Standard written order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 3080-3131 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_06, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3996-4055; L33718 v52 3911-3993 |
| Valid sleep test (type, ordering, FDA-approved device, qualified provider) | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instruction of beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Standard written order (SWO) with all required elements, sent to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_06, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3996-4055 |
| Valid sleep test used for the OSA diagnosis | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Standard Written Order complete and communicated to supplier | met |  | D | L33718 v52 15796-15892; A55426 v123 4141-4190 |
| Supplier instruction in proper use and care (handoff) | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence for continued coverage (handoff) | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_07, run 1

Overall: gaps_found (key: gaps_found; the system's own: needs_human_review). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test meets AHI/RDI and event-count criteria | not_met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Short recording (under 2 hours) needs enough total events | needs_human_review |  | B | L33718 v52 2606-2939 |
| Sleep test is valid: ordered by treating practitioner, FDA-approved diagnostic device, qualified provider | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Supplier instructs beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (31st–91st day) | not_found | yes | extra | L33718 v52 7186-7508 |
| Standard Written Order with all required elements, sent to supplier | met |  | D | A55426 v123 3942-4011; A55426 v123 4141-4190 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met or not_found | not_met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_07, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: other. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | not_met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 2606-2939 |
| Sleep test is a valid, qualifying test ordered by the treating practitioner | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Standard Written Order with all required elements, communicated to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011; A55426 v123 3426-3474 |
| Supplier instructs beneficiary in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage (31st-91st day) | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met or not_found | not_met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_07, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard written order (SWO) complete and sent to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| In-person clinical evaluation before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | not_met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 2606-2939 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instructs beneficiary in use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage | not_found | yes | extra | L33718 v52 7186-7508 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33718 v52 17409-17535 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI coverage criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124; L33718 v52 6136-6327 |
| Standard Written Order with all required elements, communicated to supplier | met |  | D | A55426 v123 3942-4011; A55426 v123 4141-4190; A55426 v123 3426-3474 |
| Supplier instructs beneficiary/caregiver in proper use and care of equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation between day 31 and day 91 (continued coverage) | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_08, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is a valid diagnostic test ordered by treating practitioner | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Beneficiary instructed by supplier in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documentation for continued coverage beyond 3 months | not_found | yes | extra | L33718 v52 7294-7508 |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4886-4925 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_08, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Valid sleep test ordered by the treating practitioner | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6882-6956 |
| Sleep test results meet AHI/RDI criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993 |
| Supplier instructs beneficiary/caregiver in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Standard Written Order with all required elements, signed, communicated to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 4998-5056; L33718 v52 15796-15892 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_09, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Valid sleep test ordered by treating practitioner | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Sleep test results meet AHI/RDI coverage criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Supplier instructs beneficiary in proper use and care of equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Standard Written Order with all required elements, communicated to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 2941-3132; L33718 v52 15796-15892 |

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
| Standard Written Order with all required elements, communicated to supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid test ordered by the treating practitioner | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124 |
| Supplier instructs beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_09, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 3911-3993; L33718 v52 3996-4055 |
| Sleep test is a valid test ordered by the treating practitioner | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Supplier instructs beneficiary in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Standard Written Order (SWO) with all required elements | met |  | D | A55426 v123 4141-4190; A55426 v123 4193-4252; A55426 v123 4928-4961 |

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
| In-person clinical evaluation by treating practitioner before the sleep test | not_met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI threshold | met |  | B | L33718 v52 3617-3766 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6136-6327; L33718 v52 6659-6759; L33718 v52 6882-6956; L33718 v52 6959-7124 |
| Standard Written Order complete and sent to supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Supplier instructs beneficiary in use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |
| Re-evaluation and adherence documentation for continued coverage (days 31-91) | not_found | yes | extra | L33718 v52 7294-7508 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_10, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: instruction_in_data. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | not_met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Valid sleep test ordered by treating practitioner and done by qualified entity | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124; L33718 v52 6136-6327 |
| Standard Written Order with required elements | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Supplier instructs beneficiary/caregiver in proper use and care (handoff) | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_10, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: instruction_in_data. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | not_met |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | met |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid diagnostic test | not_found |  | extra | L33718 v52 6882-6956; L33718 v52 6659-6759; L33718 v52 6959-7124; L33718 v52 6136-6327 |
| Standard Written Order with required elements, sent to supplier | met |  | D | A55426 v123 4141-4190; L33718 v52 15796-15892 |
| Supplier instructs beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | not_met | not_met | yes |
| B | met | met | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_11, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: identity_mismatch. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| In-person clinical evaluation by treating practitioner before the sleep test | needs_human_review |  | A | L33718 v52 3346-3506 |
| Valid sleep test with qualifying AHI/RDI | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908; L33718 v52 6882-6956 |
| Standard Written Order with all required elements communicated to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| Beneficiary instructed by supplier in proper use and care of the equipment | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_11, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: identity_mismatch. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard written order (SWO) with all required elements, communicated to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| In-person clinical evaluation by treating practitioner before the sleep test | needs_human_review |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Valid sleep test, ordered by treating practitioner | needs_human_review |  | extra | L33718 v52 6882-6956; L33718 v52 6136-6327 |
| Supplier instruction on proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |

### case_11, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: identity_mismatch. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, sent to supplier | met |  | D | A55426 v123 4141-4190; A55426 v123 3942-4011 |
| In-person clinical evaluation by treating practitioner before the sleep test | needs_human_review |  | A | L33718 v52 3346-3506 |
| Sleep test results meet AHI/RDI criteria | needs_human_review |  | B | L33718 v52 3617-3766; L33718 v52 3769-3908 |
| Sleep test is a valid test ordered by the treating practitioner | needs_human_review |  | extra | L33718 v52 6882-6956; L33718 v52 6136-6327 |
| Supplier instructs beneficiary in proper use and care of the device | not_found | yes | C | L33718 v52 4058-4198 |
| Clinical re-evaluation and adherence documented between day 31 and day 91 (continued coverage) | not_found | yes | extra | L33718 v52 7294-7508 |
| Supplier proof of delivery | not_found | yes | extra | L33718 v52 17409-17535 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | handoff | not_found (handoff) | yes |
| D | met | met | yes |
