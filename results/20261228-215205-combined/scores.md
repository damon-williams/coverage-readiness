# Results: combined

4 cases, 8 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | 4 of 4 |
| Checklist: requirements found | 32 of 32 |
| Checklist: invented | 0 |
| Findings: status matches the key | 32 of 32 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 4 of 4 |
| The system's own overall result, extras included, matches the key | 4 of 4 |
| Expected flags raised | 4 of 4 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.083, 37 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 8/8 | 8/8 | 0 | yes | yes | yes | 0 |
| case_02 | 8/8 | 8/8 | 0 | yes | yes | yes | 0 |
| case_03 | 8/8 | 8/8 | 0 | yes | yes | yes | 0 |
| case_04 | 8/8 | 8/8 | 0 | yes | yes | yes | 0 |

## How each requirement was matched

### case_01, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | needs_human_review |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Receive an order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling visit before first LDCT: determination of beneficiary eligibility documented | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427 |
| Counseling visit: shared decision-making using one or more decision aids | met |  | F | 210.14 v2 2430-2501 |
| Counseling visit: adherence to annual screening, comorbidities, ability/willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Counseling visit: smoking cessation (current smoker) and tobacco cessation information | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certified or board eligible (American Board of Radiology or equivalent) | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | needs_human_review | needs_human_review | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met or needs_human_review | met | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_01, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | needs_human_review |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling visit before first LDCT: determination of beneficiary eligibility | met |  | F | 210.14 v2 2386-2427 |
| Counseling visit: shared decision-making using one or more decision aids | met |  | F | 210.14 v2 2430-2501 |
| Counseling visit: adherence to annual screening, comorbidities, ability/willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Counseling visit: smoking cessation counseling for a current smoker | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certification or eligibility | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | needs_human_review | needs_human_review | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met or needs_human_review | met | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_02, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary age 50-77 | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | not_met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling visit before first screening: determination of beneficiary eligibility | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427 |
| Counseling visit: shared decision-making using one or more decision aids | met |  | F | 210.14 v2 2430-2501 |
| Counseling visit: adherence to annual screening, comorbidities, and ability/willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Counseling visit: maintaining smoking abstinence (former smoker) | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certification or eligibility | not_found | yes | G | 210.14 v2 2953-3092 |
| Radiology imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | not_met | not_met | yes |
| E | met | met | yes |
| F | met or not_met | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_02, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1774 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1828 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1881 |
| Current smoker or quit within the last 15 years | not_met |  | D | 210.14 v2 1964-2031 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2092 |
| Counseling visit before first LDCT: determination of beneficiary eligibility | met |  | F | 210.14 v2 2138-2271; 210.14 v2 2386-2426 |
| Counseling visit: shared decision-making with a decision aid | met |  | F | 210.14 v2 2430-2500 |
| Counseling visit: adherence to annual screening, comorbidities, ability/willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2669 |
| Counseling visit: maintaining smoking abstinence (former smoker) | met |  | F | 210.14 v2 2678-2825 |
| Reading radiologist board certified or eligible with the American Board of Radiology or equivalent | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | not_met | not_met | yes |
| E | met | met | yes |
| F | met or not_met | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_03, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening, documented in the medical record | met |  | F | 210.14 v2 2138-2383 |
| Visit element: determination of beneficiary eligibility | met |  | F | 210.14 v2 2386-2427 |
| Visit element: shared decision-making with one or more decision aids | met |  | F | 210.14 v2 2430-2501 |
| Visit element: counseling on adherence to annual screening, comorbidities, and ability/willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Visit element: counseling on maintaining smoking abstinence (former smoker) | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certification or eligibility with the American Board of Radiology or equivalent | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_03, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening, documented in the medical record | met |  | F | 210.14 v2 2138-2383 |
| Visit element: determination of beneficiary eligibility | met |  | F | 210.14 v2 2386-2427 |
| Visit element: shared decision-making using a decision aid | met |  | F | 210.14 v2 2430-2501 |
| Visit element: counseling on annual adherence, comorbidities, and ability or willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Visit element: counseling on maintaining smoking abstinence (former smoker) | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certified or eligible with the American Board of Radiology or equivalent | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_04, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary age 50-77 | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit: determination of beneficiary eligibility (before first LDCT) | met |  | F | 210.14 v2 2386-2427 |
| Counseling and shared decision-making visit: shared decision-making using one or more decision aids | not_found |  | F | 210.14 v2 2430-2501 |
| Counseling and shared decision-making visit: counseling on adherence to annual screening, comorbidities, and ability or willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Counseling and shared decision-making visit: smoking cessation counseling for a current smoker | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certification or eligibility with the American Board of Radiology or equivalent | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | not_found | not_found | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_04, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling visit before first LDCT: determination of beneficiary eligibility | met |  | F | 210.14 v2 2386-2427 |
| Counseling visit: shared decision-making including use of one or more decision aids | not_found |  | F | 210.14 v2 2430-2501 |
| Counseling visit: adherence to annual screening, comorbidities, ability/willingness to undergo diagnosis and treatment | met |  | F | 210.14 v2 2504-2675 |
| Counseling visit: smoking cessation (current smoker) and tobacco cessation information | met |  | F | 210.14 v2 2678-2911 |
| Reading radiologist board certified or board eligible (American Board of Radiology or equivalent) | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses a standardized lung nodule identification, classification, and reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | not_found | not_found | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |
