# Results: agent

6 cases, 18 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | 6 of 6 |
| Checklist: requirements found | 36 of 36 |
| Checklist: invented | 0 |
| Findings: status matches the key | 36 of 36 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 6 of 6 |
| The system's own overall result, extras included, matches the key | 6 of 6 |
| Expected flags raised | 6 of 6 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.329, 102 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_02 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_03 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_04 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_05 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_06 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |

## How each requirement was matched

### case_01, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055; L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: training in use of the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: insulin-treated or history of problematic hypoglycemia | met |  | B | L33822 v70 7196-7318; A52464 v65 9000-9191 |
| Criterion 5: in-person or telehealth visit within 6 months before the order | met |  | C | L33822 v70 7981-8218 |
| CGM product is on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage visit every six months (handoff) | not_found | yes | extra | L33822 v70 8242-8488 |
| Supply allowance A4239 billed within limit (handoff) | not_found | yes | extra | L33822 v70 9168-9336 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_01, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Criterion 1: Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920; A52464 v65 8424-8566 |
| Criterion 2: Practitioner concluded beneficiary has sufficient training on the CGM, shown by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195; A52464 v65 8722-8837 |
| Criterion 4: CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | met |  | B | L33822 v70 7196-7318; L33822 v70 7576-7786; L33822 v70 7789-7980; A52464 v65 9744-9919; A52464 v65 10432-10535 |
| Criterion 5: In-person or telehealth visit within 6 months before the order evaluating diabetes control and determining criteria 1-4 are met | met |  | C | L33822 v70 7981-8218 |
| CGM listed on PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_01, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus (documented at the visit) | met |  | A | L33822 v70 6786-6920; A52464 v65 8424-8566 |
| Criterion 2: practitioner concluded beneficiary has sufficient training with the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for insulin-treated beneficiary or one with problematic hypoglycemia | met |  | B | L33822 v70 7196-7318; A52464 v65 9000-9191 |
| Criterion 5: in-person or telehealth visit within 6 months before the CGM order | met |  | C | L33822 v70 7981-8218 |
| CGM model is listed on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10805-10982 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234; A55426 v132 2985-3176 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_02, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Training on the prescribed CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195; A52464 v65 8722-8837 |
| Insulin-treated or history of problematic hypoglycemia (criterion 4) | met |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before the order (criterion 5) | not_met |  | C | L33822 v70 7981-8218 |
| SWO communicated to supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM model is listed on the PDAC Product Classification List for E2103 | not_found | yes | extra | L33822 v70 10436-10644 |
| Supply allowance A4239 billed within limit | not_found | yes | extra | L33822 v70 9337-9460 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_02, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Training in CGM use evidenced by prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated or history of problematic hypoglycemia (criterion 4) | met |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| Visit with treating practitioner within 6 months before ordering (criterion 5) | not_met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM model is listed on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: visit every 6 months after initial prescription | not_found | yes | extra | L33822 v70 8242-8488 |
| Claim modifiers (KX/KS, CG) and proof of delivery | not_found | yes | extra | A52464 v65 12314-12372; L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_02, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: training in the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for insulin-treated beneficiary or one with problematic hypoglycemia | met |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| Criterion 5: in-person or telehealth visit within 6 months before the order | not_met |  | C | L33822 v70 7981-8218 |
| CGM model is on the PDAC Product Classification List for E2103 | to_confirm |  | extra | A52464 v65 4209-4465 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_03, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: training in use of the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM to improve glycemic control in an insulin-treated beneficiary or one with problematic hypoglycemia | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980; A52464 v65 10432-10535 |
| Criterion 5: in-person or telehealth visit within 6 months before the order | not_found |  | C | L33822 v70 7981-8218 |
| CGM product is listed on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: visit every 6 months after the initial prescription | not_found | yes | extra | L33822 v70 8242-8488 |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 3124-3175; L33822 v70 11092-11188 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | met or not_found or not_met | not_found | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_03, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (criterion 1), documented in the medical record | met |  | A | L33822 v70 6786-6920; A52464 v65 8424-8566 |
| Training in CGM use, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120; A52464 v65 8568-8720 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195; A52464 v65 8722-8837 |
| CGM prescribed to improve glycemic control: insulin-treated or problematic hypoglycemia (criterion 4) | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980; A52464 v65 9744-9919; A52464 v65 10432-10535 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering (criterion 5) | not_found |  | C | L33822 v70 7981-8218 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | not_found | yes | extra | L33822 v70 10436-10644 |
| Supplier proof of delivery | not_found | yes | extra | L33822 v70 12705-12831 |
| Follow-up visit every 6 months after initial CGM prescription (continued coverage) | not_found | yes | extra | L33822 v70 8242-8488 |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 4235-4296; A55426 v132 5006-5041; L33822 v70 11092-11188 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | met or not_found or not_met | not_found | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_03, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded beneficiary is sufficiently trained on the CGM, shown by a prescription | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | not_found |  | B | L33822 v70 7196-7318; A52464 v65 9000-9191 |
| In-person or Medicare-approved telehealth visit within 6 months before the order | not_found |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM system is listed on the PDAC Product Classification List for E2103 | to_confirm |  | extra | A52464 v65 4209-4465 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | met or not_found or not_met | not_found | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_04, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded beneficiary is trained to use the CGM, shown by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195; A52464 v65 8722-8837 |
| CGM prescribed to improve glycemic control for insulin-treated beneficiary or one with problematic hypoglycemia (criterion 4) | met |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before the order (criterion 5) | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM model is on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery kept by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_04, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: practitioner concluded beneficiary/caregiver is sufficiently trained on the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | met |  | B | L33822 v70 7319-7358; L33822 v70 7359-7468 |
| Criterion 5: in-person or telehealth visit within 6 months before the order evaluating diabetes control and determining criteria 1-4 are met | met |  | C | L33822 v70 7981-8218 |
| CGM device is listed on the PDAC Product Classification List for E2103 | not_found | yes | extra | L33822 v70 10436-10644 |
| Supplier claim modifiers (KX/KS, CG, KF as applicable) | not_found | yes | extra | A52464 v65 12314-12372 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234; A55426 v132 5197-5239 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_04, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to supplier before claim | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: practitioner concluded beneficiary is sufficiently trained on the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | met |  | B | L33822 v70 7319-7358; L33822 v70 7789-7980 |
| Criterion 5: in-person or Medicare-approved telehealth visit within 6 months before ordering | met |  | C | L33822 v70 7981-8218 |
| CGM model is on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: visit every 6 months after initial prescription | not_found | yes | extra | L33822 v70 8242-8488 |
| Supplier proof of delivery and claim modifiers | not_found | yes | extra | L33822 v70 12705-12831; A52464 v65 12314-12372 |
| Standard Written Order (SWO) with all required elements | met |  | F | A55426 v132 4185-4234 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_05, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: practitioner concluded beneficiary/caregiver is sufficiently trained on the CGM, evidenced by prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | needs_human_review |  | B | L33822 v70 7319-7358; A52464 v65 9000-9191 |
| Criterion 5: in-person or Medicare-approved telehealth visit within 6 months before the order evaluating diabetes control and determining criteria 1-4 are met | needs_human_review |  | C | L33822 v70 7981-8218 |
| CGM system is listed on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: visit every 6 months after initial prescription documenting adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Supplier billing rules: modifiers, supply allowance limits, no separate BGM, proof of delivery | not_found | yes | extra | A52464 v65 12314-12372; L33822 v70 9337-9460; L33822 v70 12705-12831 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234; A55426 v132 5042-5100 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or needs_human_review | needs_human_review | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_05, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: beneficiary trained on the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195; A52464 v65 8722-8837 |
| Criterion 4: CGM prescribed to improve glycemic control for insulin-treated beneficiary or one with problematic hypoglycemia | needs_human_review |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358; A52464 v65 9744-9919; A52464 v65 10432-10535 |
| Criterion 5: in-person or telehealth visit within 6 months before the order, determining criteria 1-4 are met | needs_human_review |  | C | L33822 v70 7981-8218 |
| CGM model is on the PDAC Product Classification List for E2103 | to_confirm |  | extra | A52464 v65 4209-4465 |
| Continued coverage: visit every 6 months after initial prescription | not_found | yes | extra | L33822 v70 8242-8488 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234; A55426 v132 5197-5239 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or needs_human_review | needs_human_review | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_05, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: treating practitioner concluded beneficiary/caregiver has sufficient CGM training, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | needs_human_review |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980 |
| Criterion 5: in-person or telehealth visit within 6 months before ordering | needs_human_review |  | C | L33822 v70 7981-8218 |
| CGM model is listed on the PDAC Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234; A55426 v132 5042-5239 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or needs_human_review | needs_human_review | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_06, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order with all required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 5006-5041; L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920; A52464 v65 8424-8566 |
| Criterion 2: practitioner concluded beneficiary has sufficient training with the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195; A52464 v65 8722-8837 |
| Criterion 4: insulin-treated or history of problematic hypoglycemia | not_met |  | B | L33822 v70 7196-7318; L33822 v70 7574-7786; L33822 v70 7787-7980; A52464 v65 10430-10535; A52464 v65 9742-9919 |
| Criterion 5: in-person or telehealth visit within 6 months before the order | not_met |  | C | L33822 v70 7981-8218 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | A52464 v65 4209-4465 |
| Continued coverage: visit every 6 months after the initial prescription | not_found | yes | extra | L33822 v70 8242-8488 |
| Proof of delivery kept by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_06, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| Criterion 1: beneficiary has diabetes mellitus (documented in the qualifying visit record) | met |  | A | L33822 v70 6786-6920; A52464 v65 8424-8566 |
| Criterion 2: treating practitioner concluded beneficiary/caregiver is sufficiently trained, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: CGM prescribed to improve glycemic control for an insulin-treated beneficiary or one with problematic hypoglycemia | not_met |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980; A52464 v65 9744-9919; A52464 v65 10432-10535 |
| Criterion 5: in-person or Medicare-approved telehealth visit within 6 months before the order | not_met |  | C | L33822 v70 7981-8218 |
| CGM system is listed on the PDAC Product Classification List for E2103 | not_found | yes | extra | L33822 v70 10436-10644 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234; A55426 v132 4930-4969; A55426 v132 5197-5239 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_06, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Criterion 1: beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Criterion 2: treating practitioner concluded beneficiary is sufficiently trained on the CGM, evidenced by prescription | met |  | D | L33822 v70 6921-7120 |
| Criterion 3: CGM prescribed in accordance with FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Criterion 4: insulin-treated or history of problematic hypoglycemia | not_met |  | B | L33822 v70 7196-7318; A52464 v65 9000-9191 |
| Visit within 6 months before ordering to evaluate diabetes control and determine criteria 1-4 are met | not_found |  | C | L33822 v70 7981-8218 |
| CGM model is on the PDAC Product Classification List for E2103 | to_confirm |  | extra | A52464 v65 4209-4465 |
| Continued coverage: visit every 6 months after initial prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Supplier proof of delivery and correct billing (modifiers, supply allowance limit) | not_found | yes | extra | L33822 v70 12705-12831; A52464 v65 12373-12431 |
| Standard Written Order with all required elements, signed, communicated to supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | not_found | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
