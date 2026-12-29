# Results: agent

6 cases, 18 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | 6 of 6 |
| Checklist: requirements found | 22 of 30 |
| Checklist: invented | 0 |
| Findings: status matches the key | 16 of 30 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 0 of 6 |
| The system's own overall result, extras included, matches the key | 3 of 6 |
| Expected flags raised | 6 of 6 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.378, 123 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 3/5 | 2/5 | 0 | **no** | yes | yes | 1 |
| case_02 | 4/5 | 4/5 | 0 | **no** | **no** | yes | 4 |
| case_03 | 4/5 | 3/5 | 0 | **no** | yes | yes | 3 |
| case_04 | 4/5 | 2/5 | 0 | **no** | yes | yes | 4 |
| case_05 | 3/5 | 3/5 | 0 | **no** | **no** | yes | 3 |
| case_06 | 4/5 | 2/5 | 0 | **no** | **no** | yes | 3 |

## How each requirement was matched

### case_01, run 1

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study result meets Group I, II or III criteria, at the time of need | met |  | A | L33797 v50 2208-2360; L33797 v50 3575-3719; L33797 v50 4920-5009; A52514 v61 19084-19145 |
| Qualifying study ordered by treating practitioner and performed in person by an acceptable tester (not a supplier) | not_met |  | A | L33797 v50 2363-2494; L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Treating practitioner evaluation of the qualifying test results documented in the medical record | met |  | A | A52514 v61 19148-19231 |
| Medical record shows a symptomatic hypoxemic patient and that home oxygen will improve the condition | met |  | D | A52514 v61 19406-19480; L33797 v50 2713-2819 |
| Concerns about variation in oxygen measurements documented, when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | E | A55426 v132 4185-4234; L33797 v50 20613-20709 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | not_met | yes |
| B | met or not_met | missing from checklist | **no** |
| C | not_met | missing from checklist | **no** |
| D | met | met | yes |
| E | met | met | yes |

### case_01, run 2

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: other. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study meeting a Group I, II or III criterion, ordered and evaluated by treating practitioner at time of need | met |  | A | L33797 v50 2363-2494; L33797 v50 3575-3719; A52514 v61 19148-19231 |
| Qualifying test performed under acceptable conditions (in person by qualified provider, not by supplier, no unsupervised home testing) | not_found |  | C | L33797 v50 9372-9740; L33797 v50 8410-8576 |
| Home oxygen will improve the beneficiary's condition; symptomatic patient documented | met |  | D | L33797 v50 2713-2819; A52514 v61 19406-19480 |
| Concerns about variation in oxygen measurements documented, when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Supplier has the SWO before claim and proof of delivery (handoff) | not_found | yes | E | L33797 v50 20613-20709; L33797 v50 22226-22352 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5042-5150 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | missing from checklist | **no** |
| C | not_met | not_found | **no** |
| D | met | met | yes |
| E | met | not_found | **no** |

### case_01, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study meeting Group I, II or III criteria | met |  | B | L33797 v50 2208-2360; L33797 v50 3575-3719; L33797 v50 4920-5009 |
| Qualifying test done at time of need and ordered/evaluated by treating practitioner | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231; A52514 v61 19084-19145 |
| Qualifying test performed in person by an acceptable tester, not a supplier | not_met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Medical record shows symptomatic hypoxemic patient (or other A–C criterion) and that home oxygen will improve condition | met |  | D | A52514 v61 19406-19480; L33797 v50 2713-2819 |
| Documentation of measurement variation concerns, when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; L33797 v50 20613-20709 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study meeting Group I or Group II criteria | met |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719; L33797 v50 4920-5009 |
| Study done at time of need, ordered and evaluated by treating practitioner | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying study performed by an acceptable provider (not a DME supplier), in person | met |  | C | L33797 v50 8410-8514; L33797 v50 9372-9528 |
| Medical record shows symptomatic hypoxemic patient who benefits from home oxygen | met |  | D | A52514 v61 19406-19480; L33797 v50 2713-2819 |
| Documentation of factors affecting oxygen measurements, when applicable | not_found |  | extra | L33797 v50 3128-3419 |
| Proof of delivery (supplier handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5197-5239; L33797 v50 20613-20709 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Qualifying blood gas study result meets Group I, II or III criteria | met |  | B | L33797 v50 2208-2360; L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5569-5633 |
| Qualifying study performed at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19084-19145 |
| Treating practitioner ordered and evaluated the qualifying study | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Study performed in person, not by a supplier | met |  | C | L33797 v50 9372-9528; L33797 v50 8410-8576 |
| Performing facility is qualified to bill Medicare for the test | to_confirm |  | C | L33797 v50 8174-8409 |
| Medical record documents the clinical scenario (A, B or C) | met |  | extra | A52514 v61 19232-19403; A52514 v61 19406-19480 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Concerns about variation in oxygen measurements documented, when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Group II continued payment: repeat qualifying test day 61-90 and new SWO | not_found | yes | extra | A52514 v61 20292-20499 |
| Supplier proof of delivery and correct coding/modifier | not_found | yes | extra | L33797 v50 22226-22352; A52514 v61 22695-22869 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5042-5100 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | to_confirm | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 3

Overall: items missing (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 1490-1625; A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim/delivery | met |  | E | L33797 v50 20613-20709 |
| Qualifying blood gas study at time of need meeting Group I, II or III criteria | met |  | A | L33797 v50 2208-2360; L33797 v50 3575-3719; L33797 v50 4920-5009; A52514 v61 19084-19145 |
| Treating practitioner ordered and evaluated the qualifying study | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying study performed by a qualified provider, not a supplier | met |  | C | L33797 v50 8174-8514 |
| Medical record shows symptomatic patient and that home oxygen will improve condition | met |  | D | A52514 v61 19406-19480; L33797 v50 2713-2819 |
| Concerns about variation in oxygen measurements documented, when applicable | not_found |  | extra | L33797 v50 3128-3419 |
| Proof of delivery (supplier handoff) | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 1

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5197-5239 |
| Qualifying blood gas study ordered, evaluated, and performed appropriately at time of need | met |  | A | L33797 v50 2363-2494; L33797 v50 2571-2710; L33797 v50 9372-9528; A52514 v61 19148-19231 |
| Qualifying hypoxemia results (Group I or II) supporting portable oxygen | not_found |  | B | L33797 v50 3575-3719; L33797 v50 4475-4748; L33797 v50 9759-9958; L33797 v50 10148-10210; L33797 v50 17548-17740; L33797 v50 4870-4917 |
| Symptomatic hypoxemic patient and home oxygen expected to improve condition | met |  | D | A52514 v61 19406-19480; L33797 v50 2713-2819 |
| Beneficiary is mobile within the home (portable system) | met |  | extra | L33797 v50 17548-17648 |
| Documentation of concerns about oxygen measurement variation (when applicable) | not_found |  | extra | L33797 v50 3128-3267 |
| Supplier proof of delivery and correct modifier (handoff) | not_found | yes | extra | L33797 v50 22226-22352; A52514 v61 22452-22516 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | missing from checklist | **no** |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 2

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying exercise oximetry result (Group I) on room air | met |  | B | L33797 v50 4475-4869; L33797 v50 10528-10613 |
| Three exercise oximetry studies documented in the same testing session | not_found |  | B | L33797 v50 9959-10147; L33797 v50 10148-10210 |
| Qualifying test ordered and evaluated by treating practitioner, performed in person at time of need | met |  | A | L33797 v50 2363-2494; L33797 v50 10211-10360; A52514 v61 19148-19231 |
| Medical record shows symptomatic hypoxemia and that home oxygen will improve condition | not_found |  | D | L33797 v50 2713-2819; A52514 v61 19406-19480; A55426 v132 11995-12177 |
| Supplier: E1392 equipment meets the code description | not_found | yes | extra | A52514 v61 27373-27602; A52514 v61 27894-28020 |
| Standard Written Order (SWO) with all required elements, signed by treating practitioner | met |  | E | A55426 v132 4185-4234; A55426 v132 5197-5239; A55426 v132 3430-3518 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | missing from checklist | **no** |
| D | met | not_found | **no** |
| E | met | met | yes |

### case_03, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 2985-3176; L33797 v50 20613-20709 |
| Qualifying blood gas study result (Group I, at rest or during exercise) | met |  | B | L33797 v50 3575-3719; L33797 v50 4475-4748; L33797 v50 17548-17740 |
| Three oximetry studies in one session when qualifying by exercise | not_met |  | B | L33797 v50 9864-9958; L33797 v50 10148-10210; L33797 v50 10049-10147 |
| Test performed in person by a qualified person, not a supplier | met |  | C | L33797 v50 9372-9528; L33797 v50 8515-8576 |
| Treating practitioner ordered and evaluated the study at the time of need; symptomatic hypoxemia documented | met |  | A | L33797 v50 2363-2494; A52514 v61 19406-19480 |
| Beneficiary mobile within the home (portable system) | met |  | extra | L33797 v50 17548-17648 |
| Oxygen in the home expected to improve the condition | met |  | D | L33797 v50 2713-2819 |
| Proof of delivery kept by supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 1

Overall: items missing (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study meeting Group I or Group II criteria, at time of need | needs_human_review |  | A | L33797 v50 2363-2494; L33797 v50 3575-3719; L33797 v50 4920-5009 |
| Qualifying study ordered by treating practitioner and performed in person by a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 9372-9528 |
| Treating practitioner evaluation of the qualifying test results documented in the medical record | needs_human_review |  | A | A52514 v61 19148-19231 |
| Symptomatic hypoxemic patient; home oxygen expected to improve condition | needs_human_review |  | D | A52514 v61 19406-19480; L33797 v50 2713-2819 |
| Supplier receives SWO before claim; proof of delivery (handoff) | not_found | yes | E | L33797 v50 20613-20709; L33797 v50 22226-22352 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 1490-1625; A55426 v132 5006-5041 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met | needs_human_review | **no** |
| E | met | not_found | **no** |

### case_04, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study result meets Group I, II or III criteria | needs_human_review |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719; L33797 v50 5569-5633 |
| Qualifying test ordered and evaluated by the treating practitioner | needs_human_review |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying test performed in person by a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514; L33797 v50 9372-9528 |
| Qualifying test performed at the time of need | met |  | A | L33797 v50 2820-2986; A52514 v61 19084-19145 |
| Medical record documents patient presentation (symptomatic hypoxemia, etc.) | needs_human_review |  | extra | A52514 v61 19232-19403; A52514 v61 19406-19480 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Concerns about variation in oxygen measurements documented, when applicable | not_found |  | extra | L33797 v50 3128-3419 |
| Medical record documents the beneficiary's condition supporting the item ordered | met |  | extra | A55426 v132 11995-12238 |
| Proof of delivery kept by supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5197-5239 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 3

Overall: items missing (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence, unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study meeting Group I, II or III criteria, performed at time of need | needs_human_review |  | A | L33797 v50 2363-2494; L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5569-5633 |
| Qualifying test performed in person by a qualified provider, not a supplier | met |  | C | L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Treating practitioner evaluated the qualifying test results; medical record shows symptomatic patient | needs_human_review |  | A | A52514 v61 19148-19231; A52514 v61 19406-19480 |
| Home oxygen is expected to improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Concerns about variation in oxygen measurements documented (when applicable) | not_found |  | extra | L33797 v50 3128-3419 |
| Supplier: SWO received, proof of delivery, correct coding and rental (handoff) | not_found | yes | E | L33797 v50 20613-20709; L33797 v50 22226-22352 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5042-5150 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | not_found | **no** |

### case_05, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) from treating practitioner | met |  | E | A55426 v132 1490-1625; A55426 v132 3430-3518 |
| Qualifying blood gas study meeting Group I, II or III criteria | met |  | B | L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5569-5633 |
| Blood gas study done at time of need, ordered and evaluated by treating practitioner | met |  | A | L33797 v50 2363-2494; L33797 v50 2987-3121; A52514 v61 19148-19231 |
| Blood gas study performed by a qualified provider, in person, not a supplier | met |  | C | L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Medical record shows symptomatic hypoxemic patient (or other A-C criterion) | met |  | extra | A52514 v61 19406-19480; A52514 v61 19483-19580 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Concerns about variations in oxygen measurements documented, when applicable | not_found |  | extra | L33797 v50 3128-3419 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_05, run 2

Overall: items missing (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 1490-1625; A55426 v132 4185-4234 |
| Qualifying blood gas study at time of need meeting Group I or Group II criteria | met |  | A | L33797 v50 2363-2494; L33797 v50 2987-3121; L33797 v50 3575-3719; L33797 v50 4920-5009 |
| Treating practitioner evaluation of the qualifying test results | met |  | A | A52514 v61 19148-19231 |
| Medical record shows symptomatic hypoxemic patient (Group I/II) and expected improvement with home oxygen | met |  | D | A52514 v61 19406-19480; A52514 v61 19483-19580; L33797 v50 2713-2819 |
| Documentation of concerns about variations in oxygen measurements, when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Medical record documents the beneficiary's diagnosis and condition supporting the item | met |  | extra | A55426 v132 11995-12238 |
| Supplier bills with N1 or N2 modifier (handoff) | not_found | yes | extra | A52514 v61 22335-22516 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | missing from checklist | **no** |
| C | met or to_confirm | missing from checklist | **no** |
| D | met | met | yes |
| E | met | met | yes |

### case_05, run 3

Overall: items missing (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) for the oxygen concentrator | met |  | E | A55426 v132 1490-1625; A55426 v132 4185-4234 |
| Qualifying blood gas study at time of need meeting Group I, II or III criteria | met |  | A | L33797 v50 2820-3121; L33797 v50 3575-3719; L33797 v50 4920-5009 |
| Treating practitioner ordered and evaluated the qualifying blood gas study | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying blood gas study performed in person by a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Medical record shows symptomatic hypoxemic patient (or other qualifying scenario) and that home oxygen will improve the condition | met |  | D | A52514 v61 19406-19480; A52514 v61 19483-19580; L33797 v50 2713-2819 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_06, run 1

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study results meeting Group I, II or III criteria | not_found |  | A | L33797 v50 2208-2360; L33797 v50 3575-3719; L33797 v50 4920-5009; A52514 v61 19084-19145 |
| Treating practitioner ordered the blood gas study and evaluated the results | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying study performed in person by a qualified provider, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Symptomatic patient and home oxygen expected to improve condition | not_found |  | D | L33797 v50 2713-2819; A52514 v61 19406-19480 |
| Documented concerns about variation in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3128-3419 |
| Supplier: proof of delivery and rental-only provision | not_found | yes | extra | L33797 v50 22226-22352; A52514 v61 16872-16981 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5197-5239; L33797 v50 20613-20709 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | not_found | **no** |
| B | not_met or not_found | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met or not_met | not_found | **no** |
| E | met | met | yes |

### case_06, run 2

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Qualifying blood gas study results at the time of need (Group I, II or III) | not_found |  | A | L33797 v50 2497-2568; A52514 v61 19084-19145; L33797 v50 3575-3719 |
| Treating practitioner ordered and evaluated the qualifying study | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying study performed in person by a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514; L33797 v50 9372-9528 |
| Medical record shows a symptomatic hypoxemic patient (or symptomatic normoxemic patient with condition improved by oxygen) and expected improvement at home | not_found |  | D | A52514 v61 19406-19480; A52514 v61 19483-19580; L33797 v50 2713-2819 |
| Concerns about variations in oxygen measurements documented (when applicable) | not_found |  | extra | L33797 v50 3128-3419 |
| Medical record documents diagnosis and condition supporting the item | met |  | extra | A55426 v132 11995-12238 |
| Proof of delivery kept by supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5042-5100 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | not_found | **no** |
| B | not_met or not_found | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met or not_met | not_found | **no** |
| E | met | met | yes |

### case_06, run 3

Overall: items missing (key: gaps_found; the system's own: needs_human_review). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, communicated to supplier | met |  | E | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| Qualifying blood gas study result meets Group I, II or III criteria | not_found |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719; L33797 v50 4475-4869; L33797 v50 4920-5009; L33797 v50 5569-5633 |
| Qualifying test was performed at time of need, in person, by a qualified provider (not a supplier) | needs_human_review |  | A | L33797 v50 2571-2710; L33797 v50 8410-8514; L33797 v50 9372-9528; A52514 v61 19084-19145 |
| Treating practitioner ordered and evaluated the qualifying test results | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Medical record shows home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record documents patient category A, B or C for initial coverage | not_found |  | extra | A52514 v61 19406-19480; A52514 v61 19483-19580 |
| Documentation of concerns about oxygen measurement variations (when applicable) | not_found |  | extra | L33797 v50 3122-3419 |
| Supplier: proof of delivery and correct coding/modifier (handoff) | not_found | yes | extra | L33797 v50 22226-22352; A52514 v61 22335-22516 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | needs_human_review | **no** |
| B | not_met or not_found | not_found | yes |
| C | met or to_confirm | missing from checklist | **no** |
| D | met or not_met | met | yes |
| E | met | met | yes |
