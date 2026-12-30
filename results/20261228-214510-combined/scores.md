# Results: combined

6 cases, 12 runs. Each case is graded on its worst run.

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
| Average per run | $0.103, 44 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_02 | 6/6 | 6/6 | 0 | yes | yes | yes | 2 |
| case_03 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_04 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_05 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_06 | 6/6 | 6/6 | 0 | yes | yes | yes | 2 |

## How each requirement was matched

### case_01, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary has sufficient training on the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7194 |
| Prescribed to improve glycemic control: insulin-treated OR history of problematic hypoglycemia (documented) | met |  | B | L33822 v70 7576-7786; A52464 v65 9425-9507; A52464 v65 9744-9919 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering, evaluating diabetes control and determining criteria (1)-(4) are met | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | F | A55426 v132 3986-4055; A55426 v132 4237-4296 |
| CGM (E2103) reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus (initial CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary is sufficiently trained on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7194 |
| Insulin-treated, or history of problematic hypoglycemia (criterion 4; either alternative suffices) | met |  | B | L33822 v70 7319-7358; L33822 v70 7574-7786; A52464 v65 9742-9919 |
| In-person or telehealth visit within 6 months before the order to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order complete, signed, and communicated to supplier | met |  | F | A55426 v132 3986-4055; A55426 v132 4185-4234 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |
| Continued coverage: follow-up visit every 6 months after the initial prescription | not_found | yes | extra | L33822 v70 8242-8488 |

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
| Beneficiary has diabetes mellitus (initial criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded beneficiary or caregiver has sufficient training on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary (criterion 4) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before the CGM order, evaluating diabetes control and determining criteria (1)-(4) are met (criterion 5) | not_met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements communicated to the supplier | met |  | F | L33822 v70 11092-11188; A55426 v132 4185-4234 |
| CGM device reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary or caregiver has sufficient training with the CGM, as evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7194 |
| Beneficiary is insulin-treated (criterion 4, first alternative) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering the CGM, evaluating diabetes control and determining criteria (1)-(4) are met | not_met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier before claim submission | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM model reviewed by the PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary has sufficient training on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| CGM is to improve glycemic control and the beneficiary is insulin-treated or has a history of problematic hypoglycemia (criterion 4) | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7359-7468 |
| In-person or telehealth visit within 6 months before ordering to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM product reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Follow-up visit every 6 months after the initial prescription to document adherence (continued coverage) | not_found | yes | extra | L33822 v70 8242-8488 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | met or not_found or not_met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_03, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary has sufficient training on the CGM, as evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated, or history of problematic hypoglycemia with required documentation | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7359-7573; A52464 v65 9425-9507 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | A55426 v132 3986-4055 |
| CGM model is reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Follow-up visit every 6 months after the initial CGM prescription to document adherence (continued coverage) | not_found | yes | extra | L33822 v70 8242-8488 |
| Supplier proof of delivery | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | met or not_found or not_met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_04, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded beneficiary has sufficient CGM training, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary, or one with problematic hypoglycemia (criterion 4) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before the order, evaluating diabetes control and determining criteria (1)-(4) are met (criterion 5) | met |  | C | L33822 v70 7981-8218; A52464 v65 8286-8566 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | F | L33822 v70 11092-11188; A55426 v132 4185-4234 |
| CGM device is reviewed by the PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: practitioner visit every 6 months after the initial prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_04, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary has sufficient training on the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Beneficiary is insulin-treated (or has problematic hypoglycemia history); either pathway is sufficient | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, signed by the treating practitioner and communicated to the supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM device is reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Follow-up visit every 6 months after the initial CGM prescription to document adherence (continued coverage) | not_found | yes | extra | L33822 v70 8242-8488 |
| Proof of delivery and supplier billing requirements (modifiers, refill contact) | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary/caregiver is sufficiently trained on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated, or history of problematic hypoglycemia, to improve glycemic control (criterion 4) | needs_human_review |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering to evaluate diabetes control (criterion 5) | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier before claim submission | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or needs_human_review | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_05, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary or caregiver has sufficient training on the prescribed CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for a beneficiary who is insulin-treated OR has a history of problematic hypoglycemia | needs_human_review |  | B | L33822 v70 7319-7358; L33822 v70 7359-7573 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering, evaluating diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with required elements, communicated to the supplier before claim submission | met |  | F | A55426 v132 3986-4055; A55426 v132 4185-4234 |
| CGM (E2103) reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: practitioner visit every 6 months after the initial CGM prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or needs_human_review | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_06, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6914 |
| Treating practitioner concluded patient has sufficient training on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7114 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7189 |
| Insulin-treated OR history of problematic hypoglycemia (criterion 4) | not_met |  | B | L33822 v70 7319-7353; L33822 v70 7576-7781; L33822 v70 7789-7980 |
| In-person or telehealth visit within 6 months before the CGM order to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with required elements, communicated to supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM device billed as E2103 has been reviewed by PDAC and is on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_06, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (initial CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Practitioner concluded patient has sufficient training on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated OR history of problematic hypoglycemia (criterion 4) | not_met |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering to evaluate diabetes control (criterion 5) | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM product reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
