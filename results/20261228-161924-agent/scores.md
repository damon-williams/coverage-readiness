# Results: agent

4 cases, 12 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | 4 of 4 |
| Checklist: requirements found | 25 of 32 |
| Checklist: invented | 0 |
| Findings: status matches the key | 24 of 32 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 2 of 4 |
| The system's own overall result, extras included, matches the key | 4 of 4 |
| Expected flags raised | 4 of 4 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.181, 70 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 8/8 | 8/8 | 0 | yes | yes | yes | 0 |
| case_02 | 5/8 | 4/8 | 0 | **no** | yes | yes | 0 |
| case_03 | 8/8 | 8/8 | 0 | yes | yes | yes | 0 |
| case_04 | 4/8 | 4/8 | 0 | **no** | yes | yes | 0 |

## How each requirement was matched

### case_01, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | needs_human_review |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427; 210.14 v2 2430-2501 |
| Reading radiologist board certified or eligible | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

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
| Counseling and shared decision-making visit before first LDCT screening | met |  | F | 210.14 v2 2138-2383 |
| Reading radiologist board certified or eligible | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | to_confirm |  | H | 210.14 v2 3141-3317 |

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

### case_01, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | needs_human_review |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening | met |  | F | 210.14 v2 2138-2383 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | needs_human_review | needs_human_review | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met or needs_human_review | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_02, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | not_met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2430-2501 |
| Reading radiologist board certified or eligible | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule reporting system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | not_met | not_met | yes |
| E | met | met | yes |
| F | met or not_met | met | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_02, run 2

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary meets LDCT screening eligibility criteria | not_met |  | A | 210.14 v2 1757-1775; 210.14 v2 1778-1829; 210.14 v2 1832-1961; 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT | met |  | F | 210.14 v2 2138-2383 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule reporting system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | not_met | **no** |
| B | met | missing from checklist | **no** |
| C | met | missing from checklist | **no** |
| D | not_met | missing from checklist | **no** |
| E | met | met | yes |
| F | met or not_met | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_02, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within the last 15 years | not_met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening | met |  | F | 210.14 v2 2138-2383 |
| Reading radiologist board certified or eligible | to_confirm |  | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | to_confirm |  | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | not_met | not_met | yes |
| E | met | met | yes |
| F | met or not_met | met | yes |
| G | handoff or to_confirm | to_confirm | yes |
| H | handoff or to_confirm | to_confirm | yes |

### case_03, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427; 210.14 v2 2430-2501; 210.14 v2 2504-2675; 210.14 v2 2678-2911 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule reporting system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_03, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2430-2501 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_03, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT | met |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427; 210.14 v2 2430-2501 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | met | met | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_04, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening | not_found |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427; 210.14 v2 2430-2501 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | not_found | not_found | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_04, run 2

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Beneficiary meets LDCT screening eligibility criteria and has an order | met |  | A | 210.14 v2 1688-1754; 210.14 v2 1757-1775; 210.14 v2 1778-1829; 210.14 v2 1832-1961; 210.14 v2 1964-2037; 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening, documented | not_found |  | F | 210.14 v2 2138-2383; 210.14 v2 2386-2427; 210.14 v2 2430-2501; 210.14 v2 2504-2675; 210.14 v2 2678-2911 |
| Reading radiologist board certified or eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | missing from checklist | **no** |
| C | met | missing from checklist | **no** |
| D | met | missing from checklist | **no** |
| E | met | missing from checklist | **no** |
| F | not_found | not_found | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |

### case_04, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Age 50-77 years | met |  | A | 210.14 v2 1757-1775 |
| Asymptomatic (no signs or symptoms of lung cancer) | met |  | B | 210.14 v2 1778-1829 |
| Tobacco smoking history of at least 20 pack-years | met |  | C | 210.14 v2 1832-1961 |
| Current smoker or quit within last 15 years | met |  | D | 210.14 v2 1964-2037 |
| Order for lung cancer screening with LDCT | met |  | E | 210.14 v2 2040-2093 |
| Counseling and shared decision-making visit before first LDCT screening | not_found |  | F | 210.14 v2 2138-2383; 210.14 v2 2430-2501; 210.14 v2 2678-2911 |
| Reading radiologist board certified/eligible | not_found | yes | G | 210.14 v2 2953-3092 |
| Imaging facility uses standardized lung nodule system | not_found | yes | H | 210.14 v2 3141-3317 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met | met | yes |
| D | met | met | yes |
| E | met | met | yes |
| F | not_found | not_found | yes |
| G | handoff or to_confirm | not_found (handoff) | yes |
| H | handoff or to_confirm | not_found (handoff) | yes |
