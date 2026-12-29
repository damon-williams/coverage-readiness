# Results: baseline

6 cases, 18 runs. Each case is graded on its worst run.

| Stage | Result |
| --- | --- |
| Policy: right one chosen | told, not scored |
| Checklist: requirements found | 28 of 30 |
| Checklist: invented | 0 |
| Findings: status matches the key | 27 of 30 |
| Findings: false "met" | 0 |
| Overall result, from the key's items only, matches the key | 4 of 6 |
| The system's own overall result, extras included, matches the key | 5 of 6 |
| Expected flags raised | 6 of 6 |
| Chart quotes not in the chart | 1 |
| Runs that failed | 0 |
| Average per run | $0.093, 48 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 5/5 | 5/5 | 0 | yes | yes | yes | 5 |
| case_02 | 5/5 | 5/5 | 0 | yes | **no** | yes | 6 |
| case_03 | 4/5 | 4/5 | 0 | **no** | yes | yes | 6 |
| case_04 | 4/5 | 4/5 | 0 | **no** | yes | yes | 3 |
| case_05 | 5/5 | 5/5 | 0 | yes | yes | yes | 3 |
| case_06 | 5/5 | 4/5 | 0 | yes | yes | yes | 3 |

## How each requirement was matched

### case_01, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements and is signed | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2488 |
| Blood gas study value meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 3575-3714 |
| Qualifying blood gas study not performed or paid for by a supplier | not_met |  | C | L33797 v50 8410-8657 |
| Qualification testing performed in person by the treating practitioner or a qualified medical professional (no unsupervised home testing) | not_found |  | extra | L33797 v50 9372-9528 |
| Oxygen in the home setting will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2806 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II criteria | met |  | extra | A52514 v61 19406-19475 |
| Documentation of any concerns about variations in oxygen measurement (age, skin pigmentation, altitude, decreased oxygen carrying capacity), when applicable | not_found |  | extra | L33797 v50 3178-3316 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_01, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements and is signed | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study result meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 2497-2568; L33797 v50 3575-3714 |
| Qualifying blood gas study performed by a treating practitioner or qualified provider/laboratory (not a supplier) | not_met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8576 |
| Qualifying blood gas study not paid for by any supplier | not_met |  | C | L33797 v50 8577-8657 |
| Qualification testing performed in person by a treating practitioner or qualified medical professional (not unsupervised or remotely supervised home testing) | not_found |  | extra | L33797 v50 9372-9528 |
| Oxygen in the home setting will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I or II criteria | met |  | extra | A52514 v61 19406-19475 |
| Documentation of any concerns for variations in oxygen measurements (age, skin pigmentation, altitude, decreased oxygen carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3267 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses the N1 modifier only if all Group I criteria are met | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_01, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: other. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas result meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 3575-3719 |
| Qualifying blood gas study performed by a qualified provider, not a supplier, and not paid for by a supplier | not_met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514; L33797 v50 8515-8576 |
| Qualification testing performed in person by a treating practitioner or qualified medical professional (home testing not valid except overnight oximetry) | not_found |  | extra | L33797 v50 9372-9528; L33797 v50 9529-9740 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I or II criteria | met |  | extra | A52514 v61 19406-19480 |
| Documentation of any concerns about variations in oxygen measurements (age, skin pigmentation, altitude, oxygen carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3267 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) has all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas result meets Group II saturation criterion | met |  | B | L33797 v50 4920-5009 |
| Group II additional condition (pulmonary hypertension determined by echocardiogram) | met |  | B | L33797 v50 5095-5320 |
| Qualifying study performed by a qualified provider, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Continued payment: repeat qualifying blood gas test between days 61 and 90 (Group II) | not_found | yes | extra | A52514 v61 20292-20499 |
| Supplier proof of delivery | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses N2 modifier on initial claim | not_found | yes | extra | A52514 v61 22695-22869 |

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
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 1490-1625 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Group II: qualifying oxygen saturation or PO2 value | met |  | B | L33797 v50 4870-4917; L33797 v50 4920-5009 |
| Group II: additional qualifying condition (pulmonary hypertension determined by echocardiogram) | met |  | B | L33797 v50 5095-5229 |
| Qualifying study performed by a treating practitioner or qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514 |
| Qualification testing performed in person by a qualified professional | met |  | extra | L33797 v50 9372-9528 |
| Testing provider is qualified to bill Medicare / test complies with MAC standards | to_confirm |  | extra | L33797 v50 7928-8173 |
| Home oxygen in the home setting will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3145-3267 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Group II continued payment: repeat qualifying blood gas test and new SWO between day 61 and 90 (handoff) | not_found | yes | extra | A52514 v61 20292-20499 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas study meets Group II saturation criterion | met |  | B | L33797 v50 4870-4917; L33797 v50 4920-5009 |
| Group II additional condition: pulmonary hypertension determined by echocardiogram | met |  | B | L33797 v50 5095-5229 |
| Qualifying blood gas study performed by a treating practitioner or qualified provider/laboratory (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8658-8763 |
| Oxygen in the home setting will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Group II continued payment: repeat qualifying blood gas test 61st-90th day after starting therapy (handoff) | not_found | yes | extra | A52514 v61 20292-20446 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 1

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | E | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas study values meet Group I exercise criterion | met |  | B | L33797 v50 4475-4748 |
| Three oximetry studies documented for exercise qualification, including exercise with oxygen applied, in the same session | not_found |  | B | L33797 v50 9759-9958; L33797 v50 10049-10147; L33797 v50 10148-10210 |
| Qualification testing performed in person by a treating practitioner or qualified medical professional, not by a supplier | met |  | extra | L33797 v50 9372-9528 |
| Oxygen in the home is expected to improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I criteria | met |  | extra | A52514 v61 19406-19480 |
| Portable system: beneficiary mobile in the home and qualifying study done at rest or during exercise | met |  | extra | L33797 v50 17548-17740 |
| Documentation of any concerns about variations in oxygen measurements (age, skin pigmentation, altitude, oxygen-carrying capacity), when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | missing from checklist | **no** |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 2

Overall: items missing (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Exercise oximetry values meet Group I criteria | met |  | B | L33797 v50 4475-4748 |
| Three oximetry studies documented in the same session (rest, exercise without oxygen, exercise with oxygen) | not_found |  | B | L33797 v50 9864-9958; L33797 v50 10049-10147; L33797 v50 10148-10210 |
| Qualification testing performed in person by a treating practitioner or qualified medical professional (not a supplier) | met |  | extra | L33797 v50 9372-9528 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Portable system: beneficiary is mobile within the home and qualifying study was at rest or during exercise | met |  | extra | L33797 v50 17548-17740 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3122-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Correct N1 modifier on the initial claim for Group I | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | missing from checklist | **no** |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 4972-5005 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I | met |  | extra | A52514 v61 19406-19480 |
| Exercise oximetry values meet the Group I exercise criterion | met |  | B | L33797 v50 4475-4748 |
| Three oximetry studies documented in the same exercise testing session (rest, exercise without oxygen, exercise with oxygen) | not_found |  | B | L33797 v50 10053-10147; L33797 v50 10148-10210 |
| Qualifying testing performed in person by a qualified practitioner or professional, and not by a supplier | met |  | C | L33797 v50 9372-9528; L33797 v50 8410-8514 |
| Oxygen in the home is expected to improve the beneficiary's condition | met |  | D | L33797 v50 2713-2806 |
| Portable system: beneficiary is mobile in the home and the qualifying study was at rest or during exercise | met |  | extra | L33797 v50 17548-17740 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 1

Overall: items missing (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234; A55426 v132 5197-5239 |
| SWO communicated to the supplier before a claim is submitted | met |  | E | L33797 v50 20613-20709 |
| Qualifying blood gas study meets Group I criteria (SpO2 at or below 88% at rest, awake, on room air) | needs_human_review |  | A | L33797 v50 3575-3719; A52514 v61 19084-19145 |
| Treating practitioner ordered and evaluated the qualifying blood gas study at the time of need | needs_human_review |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Symptomatic, hypoxemic patient meeting Group I or II (documentation criterion A) | needs_human_review |  | extra | A52514 v61 19406-19480 |
| Qualifying test performed in person by a treating practitioner or qualified professional, not by a supplier | met |  | C | L33797 v50 9372-9528; L33797 v50 8410-8514 |
| Home oxygen is expected to improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | missing from checklist | **no** |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence, unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | needs_human_review |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study meets Group I criteria (at rest, awake, room air, saturation at or below 88%) | needs_human_review |  | B | L33797 v50 3575-3719 |
| Medical record documents a symptomatic, hypoxemic patient meeting Group I or II (or another listed alternative) | needs_human_review |  | extra | A52514 v61 19232-19403; A52514 v61 19406-19480 |
| Qualifying test performed in person by a qualified professional, not by a supplier | met |  | C | L33797 v50 9372-9528; L33797 v50 8515-8576 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Documentation of concerns about variations in oxygen measurements (age, skin pigmentation, altitude, oxygen-carrying capacity), when applicable | not_found |  | extra | L33797 v50 3188-3322 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 3

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Treating practitioner ordered and evaluated a qualifying blood gas study | met |  | A | L33797 v50 2363-2494 |
| Blood gas study performed at the time of need | met |  | A | L33797 v50 2820-2986 |
| Blood gas study meets Group I (or other) qualifying criteria | needs_human_review |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719 |
| Study performed in person by a treating practitioner or qualified provider, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 9372-9528 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | met | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_05, run 1

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, signed by the treating practitioner | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; L33797 v50 2987-3121; A52514 v61 19148-19231 |
| Blood gas study result meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 3575-3719 |
| Qualifying blood gas study performed by a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8658-8763 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I or II criteria | met |  | extra | A52514 v61 19406-19480 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_05, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Qualifying blood gas study performed at the time of need | met |  | A | L33797 v50 2987-3121; A52514 v61 19084-19145 |
| Treating practitioner ordered and evaluated the qualifying blood gas study | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas result meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719 |
| Documentation of a symptomatic, hypoxemic patient who meets Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Qualifying study performed by a treating practitioner or qualified provider/laboratory, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514 |
| Qualification testing performed in person (not unsupervised or remote home testing) | met |  | extra | L33797 v50 9372-9528 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Testing hospital laboratory is qualified to bill Medicare / certified to perform the test | to_confirm |  | C | L33797 v50 8174-8409; L33797 v50 8658-8763 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | to_confirm | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_05, run 3

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2488; L33797 v50 2987-3121; A52514 v61 19148-19231 |
| Blood gas study values meet Group I criteria | met |  | B | L33797 v50 3575-3714 |
| Qualifying study performed by a treating practitioner or qualified provider/laboratory, not a supplier | met |  | C | L33797 v50 2571-2704; L33797 v50 8410-8514 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2806 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I criteria | met |  | extra | A52514 v61 19406-19475 |
| Proof of delivery maintained by the supplier (handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses the N1 modifier on the initial claim (handoff) | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_06, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | E | A55426 v132 4185-4234; L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study results meet Group I, II or III criteria (any one is enough) | not_found |  | B | L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5636-5854; A52514 v61 19232-19403 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Blood gas study performed in person by a treating practitioner or qualified provider, not a supplier | met |  | C | L33797 v50 9372-9528; L33797 v50 8515-8576 |
| Testing hospital is a Medicare-qualified provider (hospital certified to perform such tests) | to_confirm |  | C | L33797 v50 8174-8409; L33797 v50 8658-8763 |
| Documentation of concerns about variations in oxygen measurements (age, skin pigmentation, altitude, reduced oxygen-carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3267 |
| Proof of delivery (supplier handoff) | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | not_met | not_found | **no** |
| C | met or to_confirm | to_confirm | yes |
| D | met or not_met | met | yes |
| E | met | met | yes |

### case_06, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | E | A55426 v132 4185-4234; A55426 v132 3986-4055 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study results meet Group I, II or III criteria (any one is enough) | not_found |  | B | L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5569-5633; L33797 v50 5636-5854 |
| Qualifying study performed by a treating practitioner or qualified provider/laboratory (not a supplier) | met |  | C | L33797 v50 2571-2710 |
| Home oxygen is expected to improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic hypoxemic patient (Group I/II), or a symptomatic normoxemic patient with a condition that improves with oxygen, or OSA treated before testing (any one is enough) | not_found |  | extra | A52514 v61 19406-19480; A52514 v61 19483-19580 |
| Documentation of concerns about variation in oxygen measurements (age, skin pigmentation, altitude, decreased oxygen carrying capacity), when applicable | not_found |  | extra | L33797 v50 3207-3316 |
| Proof of delivery kept by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | not_met | not_found | **no** |
| C | met or to_confirm | met | yes |
| D | met or not_met | met | yes |
| E | met | met | yes |

### case_06, run 3

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements, signed by the treating practitioner | met |  | E | A55426 v132 4185-4234; A55426 v132 1490-1625 |
| SWO communicated to the supplier before a claim is submitted | met |  | E | L33797 v50 20613-20709 |
| Qualifying hypoxemia criteria met: Group I, II or III (any one is enough) | not_found |  | B | L33797 v50 3575-3719; L33797 v50 4475-4748; L33797 v50 5636-5854; L33797 v50 6926-6985 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas study not performed by a supplier | met |  | C | L33797 v50 8410-8514 |
| Testing provider is qualified to bill Medicare for the test | to_confirm |  | C | L33797 v50 8174-8409 |
| Provision of oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Documentation of concerns about variations in oxygen measurements (age, skin pigmentation, altitude, decreased oxygen carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | not_met | not_found | **no** |
| C | met or to_confirm | to_confirm | yes |
| D | met or not_met | met | yes |
| E | met | met | yes |
