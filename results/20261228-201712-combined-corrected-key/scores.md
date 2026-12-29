# Results: combined

6 cases, 6 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | 6 of 6 |
| Checklist: requirements found | 30 of 30 |
| Checklist: invented | 0 |
| Findings: status matches the key | 30 of 30 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 6 of 6 |
| The system's own overall result, extras included, matches the key | 5 of 6 |
| Expected flags raised | 6 of 6 |
| Chart quotes not in the chart | 0 |
| Runs that failed | 0 |
| Average per run | $0.125, 55 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 5/5 | 5/5 | 0 | yes | yes | yes | 2 |
| case_02 | 5/5 | 5/5 | 0 | yes | **no** | yes | 4 |
| case_03 | 5/5 | 5/5 | 0 | yes | yes | yes | 4 |
| case_04 | 5/5 | 5/5 | 0 | yes | yes | yes | 3 |
| case_05 | 5/5 | 5/5 | 0 | yes | yes | yes | 4 |
| case_06 | 5/5 | 5/5 | 0 | yes | yes | yes | 3 |

## How each requirement was matched

### case_01, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas result meets a Group I criterion and the patient is symptomatic and hypoxemic | met |  | B | L33797 v50 3575-3714; A52514 v61 19406-19480 |
| Qualifying blood gas study performed by a treating practitioner or qualified provider, not a supplier, and not paid for by a supplier | not_met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8576; L33797 v50 8577-8657 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses the correct initial-claim modifier (N1 for Group I) | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study meets Group II saturation criterion | met |  | B | L33797 v50 4920-5009 |
| Group II additional condition: pulmonary hypertension determined by echocardiogram | met |  | B | L33797 v50 5095-5230 |
| Study performed in person by a qualified provider, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 8515-8576; L33797 v50 9372-9528 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements, when applicable | not_found |  | extra | L33797 v50 3188-3267 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Continued payment for Group II: repeat qualifying blood gas test between days 61 and 90 and a new SWO | not_found | yes | extra | A52514 v61 20292-20499; A52514 v61 20502-20541 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas study meets Group I exercise criteria | met |  | B | L33797 v50 4475-4748 |
| Exercise testing documented as three oximetry studies in the same session, including exercise with oxygen applied | not_found |  | B | L33797 v50 9759-9958; L33797 v50 10049-10147; L33797 v50 10148-10210 |
| Qualification testing performed in person by a treating practitioner or qualified medical professional | met |  | C | L33797 v50 9372-9528 |
| Qualifying study not performed by a supplier | met |  | C | L33797 v50 8515-8576 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Portable system: beneficiary is mobile within the home and qualifying study was at rest or during exercise | met |  | extra | L33797 v50 17548-17740 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3122-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, signed by the treating practitioner | met |  | E | A55426 v132 3986-4055; A55426 v132 4185-4234 |
| Blood gas study meets Group I criteria (saturation at or below 88% at rest, awake, on room air) | needs_human_review |  | B | L33797 v50 3575-3719 |
| Treating practitioner ordered and evaluated the qualifying blood gas study | needs_human_review |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Qualifying study performed at the time of need | met |  | A | L33797 v50 2820-2986 |
| Study performed in person by a treating practitioner or qualified provider/laboratory, not a supplier | met |  | C | L33797 v50 2571-2710 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | needs_human_review |  | extra | A52514 v61 19406-19480 |
| Documentation of any concerns about variations in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3128-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_05, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, signed by the treating practitioner | met |  | E | A55426 v132 4185-4234; A55426 v132 4972-5005 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Qualifying blood gas study meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 3575-3714 |
| Qualifying blood gas study performed at the time of need (within 2 days of hospital discharge) | met |  | A | L33797 v50 2987-3121; A52514 v61 19084-19139 |
| Treating practitioner ordered and evaluated the qualifying blood gas study | met |  | A | L33797 v50 2363-2488; A52514 v61 19148-19231 |
| Qualifying study not performed or paid for by a supplier | met |  | C | L33797 v50 8410-8576 |
| Hospital laboratory is certified/qualified to perform and bill the blood gas test | to_confirm |  | extra | L33797 v50 8658-8763 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2806 |
| Medical record documents a symptomatic, hypoxemic patient who meets Group I or II | met |  | extra | A52514 v61 19406-19475 |
| Supplier maintains proof of delivery (handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses the N1 modifier on the initial claim (handoff) | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_06, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements and is signed by the treating practitioner | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a blood gas study performed at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study meets Group I, II or III criteria (any one is enough) | not_found |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5636-5854 |
| Medical record documents one of the A-C patient scenarios (symptomatic hypoxemic, symptomatic normoxemic with oxygen-responsive condition, or OSA treated before testing) | not_found |  | extra | A52514 v61 19232-19403; A52514 v61 19483-19580 |
| Study performed by a treating practitioner or qualified provider/laboratory (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8515-8576 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Record describes any concerns about oximetry variation (age, skin pigmentation, altitude, reduced oxygen-carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3267 |
| Proof of delivery kept by supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | not_met or not_found | not_found | yes |
| C | met or to_confirm | met | yes |
| D | met or not_met | met | yes |
| E | met | met | yes |
