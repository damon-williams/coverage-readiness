# Results: combined

6 cases, 12 runs. Each case is graded on its worst run.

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
| Average per run | $0.110, 53 seconds |

| Case | Found | Findings | False met | Overall | Own overall | Flags | Extras |
| --- | --- | --- | --- | --- | --- | --- | --- |
| case_01 | 5/5 | 5/5 | 0 | yes | yes | yes | 4 |
| case_02 | 5/5 | 5/5 | 0 | yes | **no** | yes | 6 |
| case_03 | 5/5 | 5/5 | 0 | yes | yes | yes | 4 |
| case_04 | 5/5 | 5/5 | 0 | yes | yes | yes | 3 |
| case_05 | 5/5 | 5/5 | 0 | yes | yes | yes | 3 |
| case_06 | 5/5 | 5/5 | 0 | yes | yes | yes | 2 |

## How each requirement was matched

### case_01, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study value meets Group I criteria (at rest, awake, room air) | met |  | B | L33797 v50 3573-3719 |
| Qualifying blood gas study performed by a qualified provider, not a supplier | not_met |  | C | L33797 v50 8410-8576 |
| Qualifying blood gas study not paid for by any supplier | not_met |  | C | L33797 v50 8577-8657 |
| Oxygen qualification testing performed in person by a treating practitioner or qualified medical professional | not_found |  | C | L33797 v50 9372-9528 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements, when applicable | not_found |  | extra | L33797 v50 3178-3322 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses the correct N-modifier on the initial claim | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | met or not_met | met | yes |
| C | not_met | not_met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_01, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Treating practitioner ordered and evaluated a blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas study value meets Group I criteria | met |  | B | L33797 v50 3575-3719 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II (alternative A of initial documentation) | met |  | extra | A52514 v61 19406-19480 |
| Oxygen in the home is expected to improve the patient's condition | met |  | D | L33797 v50 2713-2819 |
| Qualifying blood gas study performed by a treating practitioner or qualified provider/laboratory (not a supplier), in person by a qualified professional | not_met |  | C | L33797 v50 8410-8576; L33797 v50 9372-9528 |
| Qualifying blood gas study not paid for by any supplier | not_met |  | C | L33797 v50 8577-8657 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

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
| Standard Written Order (SWO) with all required elements, communicated to the supplier | met |  | E | A55426 v132 4185-4234; L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study value meets Group II saturation criterion | met |  | B | L33797 v50 4920-5009 |
| Group II additional finding (pulmonary hypertension by echocardiogram) | met |  | B | L33797 v50 5095-5230 |
| Study performed in person by a qualified provider, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514 |
| Testing hospital is a certified/qualified provider (fact about another organization) | to_confirm |  | extra | L33797 v50 8658-8763 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3178-3267 |
| Proof of delivery (supplier handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Correct modifier on initial claim (N2 for Group II) (supplier handoff) | not_found | yes | extra | A52514 v61 22695-22869 |
| Group II continued payment: repeat qualifying blood gas test between days 61-90 and a new SWO (future handoff) | not_found | yes | extra | A52514 v61 20292-20446 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_02, run 2

Overall: documentation_looks_complete (key: documentation_looks_complete; the system's own: documentation_looks_complete). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study ordered and evaluated by the treating practitioner at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study result meets Group II criteria (saturation 89% plus pulmonary hypertension by echocardiogram) | met |  | B | L33797 v50 4920-5009; L33797 v50 5095-5320 |
| Study performed by a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514 |
| Qualification testing performed in person by a qualified professional | met |  | C | L33797 v50 9372-9528 |
| Home oxygen is expected to improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I or II | met |  | A | A52514 v61 19406-19480; A52514 v61 19084-19145 |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Continued payment (Group II): repeat qualifying blood gas test between days 61 and 90 of therapy | not_found | yes | extra | A52514 v61 20292-20499 |
| Continued payment (Group II): new SWO by the treating practitioner | not_found | yes | extra | A52514 v61 20502-20541 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | met | met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 1

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study meets Group I exercise criteria | met |  | B | L33797 v50 4475-4748; L33797 v50 10528-10613 |
| Exercise testing: three oximetry studies documented in the same session, including exercise with oxygen applied | not_found |  | B | L33797 v50 10049-10146; L33797 v50 10148-10210 |
| Exercise testing performed in person by a treating practitioner or qualified medical professional | met |  | C | L33797 v50 9372-9528 |
| Qualifying study performed by a treating practitioner or qualified provider, not a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 8515-8576 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2806 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I | met |  | extra | A52514 v61 19406-19480 |
| Portable system: beneficiary is mobile within the home and the qualifying study was at rest or during exercise | met |  | extra | L33797 v50 17548-17740 |
| Proof of delivery maintained by supplier (handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| Supplier uses the N1 modifier only if all Group I criteria are met (handoff) | not_found | yes | extra | A52514 v61 22519-22692 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_found | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_03, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: none. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494 |
| Blood gas result meets a Group I criterion (exercise desaturation with normal resting saturation) | met |  | B | L33797 v50 4475-4748 |
| Three oximetry studies documented for exercise qualification, including exercise with oxygen applied, all in the same session | not_met |  | B | L33797 v50 10049-10147 |
| Qualification testing performed in person by a treating practitioner or qualified medical professional (not a supplier) | met |  | C | L33797 v50 9372-9528 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Portable system: beneficiary is mobile within the home and the qualifying study was at rest or during exercise | met |  | extra | L33797 v50 17548-17740 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Documentation of concerns about variations in oxygen measurements (age, skin pigmentation, altitude, reduced oxygen-carrying capacity), when applicable | not_found |  | extra | L33797 v50 3122-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met | met | yes |
| B | not_found or not_met | not_met | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 1

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Qualifying blood gas study meets Group I criteria (at rest, awake, room air: SpO2 88% or lower) | needs_human_review |  | B | L33797 v50 3575-3714 |
| Treating practitioner ordered and evaluated the qualifying blood gas study at the time of need | needs_human_review |  | A | L33797 v50 2363-2488; A52514 v61 19148-19231 |
| Medical record shows a symptomatic, hypoxemic patient meeting Group I (or II) criteria | needs_human_review |  | A | A52514 v61 19406-19475; A52514 v61 19084-19139 |
| Study performed in person by a treating practitioner or qualified provider, not by a supplier | met |  | C | L33797 v50 2571-2704; L33797 v50 9372-9528; L33797 v50 8410-8514 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2818 |
| Documentation of concerns about variations in oxygen measurements (when applicable) | not_found |  | extra | L33797 v50 3128-3419 |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or needs_human_review | needs_human_review | yes |
| B | needs_human_review | needs_human_review | yes |
| C | met or to_confirm | met | yes |
| D | met | met | yes |
| E | met | met | yes |

### case_04, run 2

Overall: needs_human_review (key: needs_human_review; the system's own: needs_human_review). Flags raised: conflicting_evidence. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | needs_human_review |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study result meets Group I (or Group II) criteria | needs_human_review |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719 |
| Qualifying study performed in person by a treating practitioner or qualified provider, not by a supplier | met |  | C | L33797 v50 2571-2710; L33797 v50 9372-9528 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I or II (or another listed A-C situation) | needs_human_review |  | extra | A52514 v61 19406-19480 |
| Record describes any concerns about variations in oxygen measurements (age, skin pigmentation, altitude, reduced oxygen-carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3267 |
| Proof of delivery kept by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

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
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; L33797 v50 2987-3121 |
| Blood gas study meets Group I criteria | met |  | B | L33797 v50 2497-2568; L33797 v50 3575-3719 |
| Qualifying study performed by an acceptable provider (not a supplier) | met |  | C | L33797 v50 2571-2710 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record shows a symptomatic, hypoxemic patient who meets Group I or II | met |  | extra | A52514 v61 18995-19081; A52514 v61 19406-19480 |
| Proof of delivery (supplier handoff) | not_found | yes | extra | L33797 v50 22226-22352 |
| N1 modifier on the initial claim (supplier handoff) | not_found | yes | extra | A52514 v61 22519-22692 |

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
| Standard Written Order contains all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | A55426 v132 3986-4055 |
| Treating practitioner ordered and evaluated a qualifying blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; L33797 v50 2987-3121 |
| Blood gas study result meets Group I criteria | met |  | B | L33797 v50 3575-3719 |
| Qualifying blood gas study performed by a treating practitioner or qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710; L33797 v50 8410-8514 |
| Home oxygen will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Medical record documents a symptomatic, hypoxemic patient meeting Group I or II | met |  | extra | A52514 v61 19406-19480 |
| Proof of delivery maintained by supplier | not_found | yes | extra | L33797 v50 22226-22352 |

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
| Standard Written Order (SWO) with all required elements, signed by the treating practitioner | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before a claim is submitted | met |  | E | L33797 v50 20613-20709 |
| Treating practitioner ordered and evaluated a blood gas study performed at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study performed by a treating practitioner or a qualified provider (not a supplier) | met |  | C | L33797 v50 2571-2710 |
| Patient qualifies under Group I, II or III (any one is enough), with chart evidence of a symptomatic hypoxemic patient or a symptomatic normoxemic patient with a condition that improves with oxygen | not_found |  | B | L33797 v50 3526-3572; L33797 v50 4870-4917; A52514 v61 19232-19403 |
| Provision of oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Documentation of any concerns about variations in oxygen measurements (age, skin pigmentation, altitude, decreased oxygen carrying capacity), when applicable | not_found |  | extra | L33797 v50 3128-3419 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | not_met or not_found | not_found | yes |
| C | met or to_confirm | met | yes |
| D | met or not_met | met | yes |
| E | met | met | yes |

### case_06, run 2

Overall: gaps_found (key: gaps_found; the system's own: gaps_found). Flags raised: unclear_policy. Missing: none.

| Requirement | Status | Handoff | Matches | Policy position |
| --- | --- | --- | --- | --- |
| Standard Written Order (SWO) with all required elements | met |  | E | A55426 v132 4185-4234 |
| SWO communicated to the supplier before claim submission | met |  | E | L33797 v50 20613-20709 |
| Qualifying blood gas study results meeting Group I, II or III criteria (any one is enough) | not_found |  | B | L33797 v50 3575-3719; L33797 v50 4920-5009; L33797 v50 5636-5854; A52514 v61 19232-19403 |
| Treating practitioner ordered and evaluated the blood gas study at the time of need | met |  | A | L33797 v50 2363-2494; A52514 v61 19148-19231 |
| Blood gas study performed by a qualified provider (not a supplier) | met |  | C | L33797 v50 8410-8514; L33797 v50 2571-2710 |
| Oxygen in the home will improve the beneficiary's condition | met |  | D | L33797 v50 2713-2819 |
| Proof of delivery maintained by the supplier | not_found | yes | extra | L33797 v50 22226-22352 |

| Key item | Expected | Got | Correct |
| --- | --- | --- | --- |
| A | met or not_met | met | yes |
| B | not_met or not_found | not_found | yes |
| C | met or to_confirm | met | yes |
| D | met or not_met | met | yes |
| E | met | met | yes |
