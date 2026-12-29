# Results: baseline

6 cases, 18 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | told, not scored |
| Checklist: requirements found | 36 of 36 |
| Checklist: invented | 0 |
| Findings: status matches the key | 36 of 36 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 6 of 6 |
| The system's own overall result, extras included, matches the key | 6 of 6 |
| Expected flags raised | 6 of 6 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.071, 34 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 6/6 | 6/6 | 0 | yes | yes | yes | 4 |
| case_02 | 6/6 | 6/6 | 0 | yes | yes | yes | 2 |
| case_03 | 6/6 | 6/6 | 0 | yes | yes | yes | 2 |
| case_04 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |
| case_05 | 6/6 | 6/6 | 0 | yes | yes | yes | 2 |
| case_06 | 6/6 | 6/6 | 0 | yes | yes | yes | 3 |

## How each requirement was matched

### case_01, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (initial criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Practitioner concluded patient has sufficient training on the CGM, evidenced by a prescription (initial criterion 2) | met |  | D | L33822 v70 7025-7114 |
| CGM prescribed in accordance with its FDA indications for use (initial criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated OR history of problematic hypoglycemia (recurrent level 2 events despite multiple treatment changes, or one level 3 event) (initial criterion 4) | met |  | B | L33822 v70 7576-7781; A52464 v65 9425-9502; A52464 v65 9744-9919 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering, evaluating diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM billed as E2103 has been reviewed by the PDAC and is listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |
| Follow-up visit every 6 months after the initial CGM prescription to document adherence (continued coverage) | not_found | yes | extra | L33822 v70 8242-8488 |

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
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6823 |
| Treating practitioner concluded the beneficiary has sufficient training on the prescribed CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7114 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7189 |
| Insulin-treated, or history of problematic hypoglycemia (recurrent level 2 events despite multiple treatment adjustments) | met |  | B | L33822 v70 7576-7786; A52464 v65 9744-9919 |
| In-person or Medicare-approved telehealth visit within 6 months before the order to evaluate diabetes control and determine the criteria are met | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM system reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: in-person or telehealth visit every 6 months after the initial prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Claim modifier (KS for non-insulin-treated beneficiary) | not_found | yes | extra | A52464 v65 12373-12431 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary has sufficient training on the CGM, as evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated or history of problematic hypoglycemia (criterion 4) – recurrent level 2 events pathway | met |  | B | L33822 v70 7576-7786; A52464 v65 9744-9919 |
| In-person or telehealth visit within 6 months before ordering to evaluate diabetes control and determine criteria are met | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with required elements, communicated to the supplier | met |  | F | L33822 v70 11092-11188; A55426 v132 4185-4234 |
| CGM billed as E2103 is reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33822 v70 12705-12831 |
| Follow-up visit every 6 months after initial prescription to document adherence (handoff) | not_found | yes | extra | L33822 v70 8242-8488 |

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
| Beneficiary has diabetes mellitus (initial CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded beneficiary/caregiver is sufficiently trained, as evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary (criterion 4) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering the CGM, with determination that criteria (1)-(4) are met (criterion 5) | not_met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier before claim submission | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6914 |
| Treating practitioner concluded beneficiary or caregiver is sufficiently trained on the prescribed CGM, as evidenced by a prescription | met |  | D | L33822 v70 6921-7114 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7189 |
| CGM prescribed to improve glycemic control for a beneficiary who is insulin-treated (or has problematic hypoglycemia) | met |  | B | L33822 v70 7319-7353 |
| In-person or Medicare-approved telehealth visit within 6 months before the CGM order, evaluating diabetes control and determining criteria (1)-(4) are met | not_met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier before claim submission | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM billed as E2103 has been reviewed by PDAC and is listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |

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
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Practitioner concluded patient/caregiver is sufficiently trained, as evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary (or one with problematic hypoglycemia) | met |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or telehealth visit within 6 months before ordering the CGM | not_met |  | C | L33822 v70 7981-8218 |
| Standard Written Order (SWO) with required elements communicated to supplier | met |  | F | L33822 v70 11092-11188; A55426 v132 4185-4234 |
| CGM device reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |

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
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the patient has sufficient training on the prescribed CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7194 |
| CGM prescribed to improve glycemic control for a patient who is insulin-treated OR has a history of problematic hypoglycemia (documented per policy) | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7574-7786; L33822 v70 7787-7980 |
| In-person or Medicare-approved telehealth visit within 6 months before the order, evaluating diabetes control and determining criteria (1)-(4) are met | not_found |  | C | L33822 v70 7981-8218 |
| Standard Written Order (SWO) with all required elements, signed, communicated to supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded patient has sufficient training on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7194 |
| Insulin-treated OR history of problematic hypoglycemia, with required documentation (criterion 4) | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; A52464 v65 9742-9919 |
| In-person or telehealth visit within 6 months before ordering to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found | not_found | yes |
| C | met or not_found or not_met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_03, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus (CGM initial criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the patient is sufficiently trained on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated OR history of problematic hypoglycemia (criterion 4) | not_found |  | B | L33822 v70 7319-7358; L33822 v70 7359-7573; L33822 v70 7789-7980 |
| In-person or telehealth visit within 6 months before the order, evaluating diabetes control and determining criteria (1)-(4) are met (criterion 5) | not_found |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM (E2103) reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Treating practitioner concluded patient is sufficiently trained on the CGM, as evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary (criterion 4) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering, evaluating diabetes control and determining criteria (1)-(4) are met | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, signed and communicated to the supplier | met |  | F | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| CGM device (E2103) reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |
| Continued coverage: follow-up visit every 6 months after the initial CGM prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |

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
| Treating practitioner concluded beneficiary has sufficient training on the CGM, evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7194 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary (or one with problematic hypoglycemia) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering the CGM | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before a claim is submitted | met |  | F | L33822 v70 11092-11188 |
| CGM (E2103) reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: visit every 6 months after the initial CGM prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Supplier proof of delivery | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the beneficiary has sufficient CGM training, evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7194 |
| CGM prescribed to improve glycemic control for an insulin-treated beneficiary (or one with problematic hypoglycemia) | met |  | B | L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering the CGM, evaluating diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard written order contains all required elements and is signed | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM product reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Continued coverage: visit every 6 months after the initial CGM prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded beneficiary/caregiver is sufficiently trained on the CGM, as evidenced by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7194 |
| CGM prescribed to improve glycemic control for a beneficiary who is insulin-treated (or has problematic hypoglycemia) | needs_human_review |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering to evaluate diabetes control and determine criteria (1)-(4) met | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | F | A55426 v132 3986-4055 |
| CGM billed as E2103 is reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded patient/caregiver is sufficiently trained, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated, or history of problematic hypoglycemia (criterion 4) | needs_human_review |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or Medicare-approved telehealth visit within 6 months before ordering | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM billed as E2103 is reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or needs_human_review | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_05, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Practitioner concluded beneficiary/caregiver has sufficient training, evidenced by a prescription | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated or history of problematic hypoglycemia (to improve glycemic control) | needs_human_review |  | B | L33822 v70 7196-7318; L33822 v70 7319-7358 |
| In-person or telehealth visit within 6 months before the order to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM (E2103) reviewed by PDAC and listed on the Product Classification List | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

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
| Beneficiary has diabetes mellitus (CGM criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Training on the prescribed CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated, or history of problematic hypoglycemia (criterion 4) | not_met |  | B | L33822 v70 7319-7358; L33822 v70 7574-7786; L33822 v70 7787-7980 |
| In-person or telehealth visit within 6 months before ordering to evaluate diabetes control | met |  | C | L33822 v70 7981-8166 |
| Standard Written Order communicated to supplier with all required elements | met |  | F | L33822 v70 11092-11188; A55426 v132 4185-4234 |
| CGM model reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33822 v70 12705-12831 |
| Continued coverage: visit every 6 months after initial prescription to document adherence | not_found | yes | extra | L33822 v70 8242-8488 |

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
| Beneficiary has diabetes mellitus (CGM initial criterion 1) | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded patient has sufficient training on the CGM, evidenced by a prescription (criterion 2) | met |  | D | L33822 v70 6921-7120 |
| CGM prescribed in accordance with its FDA indications for use (criterion 3) | met |  | E | L33822 v70 7121-7195 |
| Insulin-treated OR history of problematic hypoglycemia (criterion 4) | not_met |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980 |
| In-person or telehealth visit within 6 months before the order to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order with all required elements, communicated to the supplier | met |  | F | A55426 v132 4185-4234; L33822 v70 11092-11188 |
| CGM system reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |

### case_06, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary has diabetes mellitus | met |  | A | L33822 v70 6786-6920 |
| Treating practitioner concluded the patient has sufficient training on the CGM, shown by a prescription | met |  | D | L33822 v70 6921-7119 |
| CGM prescribed in accordance with its FDA indications for use | met |  | E | L33822 v70 7121-7194 |
| Insulin-treated, or history of problematic hypoglycemia (level 2 recurrent, or one level 3 event) | not_met |  | B | L33822 v70 7319-7358; L33822 v70 7576-7786; L33822 v70 7789-7980 |
| In-person or telehealth visit within 6 months before the CGM order to evaluate diabetes control | met |  | C | L33822 v70 7981-8218 |
| Standard Written Order contains all required elements | met |  | F | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | F | L33822 v70 11092-11188 |
| CGM model is reviewed by PDAC and listed on the Product Classification List for E2103 | to_confirm |  | extra | L33822 v70 10436-10644 |
| Supplier maintains proof of delivery | not_found | yes | extra | L33822 v70 12705-12831 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_met | not_met | yes |
| C | met or not_met or not_found | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
