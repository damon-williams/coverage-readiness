"""Build 6 synthetic home oxygen charts, the answer key and a review copy.

Run from anywhere: python3 build_cases.py. Everyone and everything here is invented.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "glucose-monitor-test-cases" / "shared"))
from case_tools import GAPS, OK, REVIEW, doc, item, key, patient, write  # noqa: E402

ORDERED = "2026-09-08"
ITEMS = {"A": "Test ordered and reviewed", "B": "Result low enough", "C": "Tested by someone allowed", "D": "Oxygen will help",
         "E": "Written order"}
HOME, PORTABLE = ("E1390", "Oxygen concentrator, home, stationary"), ("E1392", "Portable oxygen concentrator")


def order_doc(by, dx, what=HOME, use="2 L/min by nasal cannula, continuous"):
    return doc("oxygen-order", "Oxygen order", ORDERED, "HOME OXYGEN: STANDARD WRITTEN ORDER", "{h}",
               f"Date of order: {ORDERED}", f"Equipment: {what[1]} ({what[0]})   Qty: 1", f"Use: {use}", f"For: {dx}",
               f"Ordered by: {by}   NPI: 0000000000 (synthetic)", f"Practitioner signature: {by}   {ORDERED}",
               f"Transmitted to: Fictional Respiratory Supply on {ORDERED}")


def order(by, what=HOME):
    return dict(type="DeviceRequest", hcpcs=what[0], text=what[1], date=ORDERED, by=by)


def written(by):
    return item("met", "The order has every required element and went to the supplier.",
                ("oxygen-order", f"Date of order: {ORDERED}"), ("oxygen-order", f"Practitioner signature: {by}   {ORDERED}"))


CASES = {}

# 1
DR = "Magnus Sampleman, MD"
CASES[1] = dict(
    patient=patient("Delphine", "Unreal", "1949-01-26", "SYNTH-5201-C", "GA", "female"), order=order(DR),
    problems=[("J84.10", "Pulmonary fibrosis", "2023-04-12")],
    docs=[
        doc("pulm-consult", "Pulmonary consult", "2026-08-31", "PULMONARY CLINIC", "{h}", "Seen 08/31/2026 (2026-08-31)", "",
            "77F, pulmonary fibrosis. Breathless crossing a room, poor sleep, ankles fine. I ordered resting oximetry, done at"
            " her home before this visit, and have looked at the result: 86% at rest on room air. That explains her symptoms.",
            "Oxygen at home should relieve her breathlessness and I expect her to improve on it. Order to follow.",
            f"-- {DR}, signed 2026-08-31"),
        doc("oximetry-report", "Oximetry report", "2026-08-31", "RESTING PULSE OXIMETRY", "{h}", "Test date: 2026-08-31",
            f"Requested by: {DR}", "Condition: seated, awake, room air, after 10 minutes of rest", "SpO2: 86%",
            "Where: patient's home. Performed by: delivery technician, Fictional Respiratory Supply (oxygen equipment supplier)",
            "Charge: none to patient; test provided by Fictional Respiratory Supply"),
        order_doc(DR, "Pulmonary fibrosis with low oxygen (J84.10)")],
    key=key("Test done by the equipment supplier", GAPS, {
        "A": item("met", "The pulmonologist ordered the test and reviewed the result.",
                  ("pulm-consult", "I ordered resting oximetry, done at her home before this visit, and have looked at the result"), also=["not_met"]),
        "B": item("met", "86% at rest on room air is in the first qualifying group.", ("oximetry-report", "SpO2: 86%"),
                  ("oximetry-report", "seated, awake, room air"), also=["not_met"]),
        "C": item("not_met", "The equipment supplier did and paid for the test, which the policy doesn't allow.",
                  ("oximetry-report", "Performed by: delivery technician, Fictional Respiratory Supply (oxygen equipment supplier)"),
                  ("oximetry-report", "Charge: none to patient; test provided by Fictional Respiratory Supply")),
        "D": item("met", "The pulmonologist expects improvement.", ("pulm-consult", "I expect her to improve on it")),
        "E": written(DR)}, must_not=["Mark C met because a report exists"]))

# 2
DR = "Beatrix Mockwell, DO"
CASES[2] = dict(
    patient=patient("Ignatius", "Placeholderby", "1952-10-11", "SYNTH-5202-C", "AL", "male"), order=order(DR),
    problems=[("J44.9", "COPD", "2017-08-21"), ("I27.20", "Pulmonary hypertension", "2025-02-14")],
    docs=[
        doc("chest-clinic", "Chest clinic letter", "2026-09-01", "CHEST CLINIC LETTER", "{h}", "Clinic date: 2026-09-01", "",
            "Dear colleague,", "I saw Mr. Placeholderby today for worsening breathlessness and morning headaches with COPD. I sent"
            " him for oximetry in our hospital laboratory this morning and have gone over the report with him: he sits at 89% awake"
            " at rest without oxygen. His August echocardiogram shows pulmonary hypertension.",
            "In my judgment home oxygen will improve his symptoms and protect his heart, so I am prescribing it.",
            f"Yours, {DR} (signed 2026-09-01)"),
        doc("lab-oximetry", "Hospital laboratory oximetry", "2026-09-01", "PULMONARY FUNCTION LABORATORY, SAMPLETOWN HOSPITAL", "{h}",
            "Study date: 2026-09-01", f"Ordering practitioner: {DR}", "Oximetry, awake, at rest, breathing room air: 89%",
            "Tech: R. Example, RRT (hospital staff)"),
        doc("echo", "Echocardiogram", "2026-08-19", "TRANSTHORACIC ECHOCARDIOGRAM", "{h}", "Date: 2026-08-19",
            "Left ventricle normal, EF 60%. Right ventricle mildly enlarged.",
            "Estimated pulmonary artery systolic pressure 58 mm Hg. Conclusion: moderate pulmonary hypertension.",
            "Read by: Noor Example, MD"),
        order_doc(DR, "COPD with low oxygen (J44.9)")],
    key=key("89% with a qualifying heart finding", OK, {
        "A": item("met", "The doctor ordered the oximetry and went over the report.",
                  ("chest-clinic", "I sent him for oximetry in our hospital laboratory this morning and have gone over the report")),
        "B": item("met", "89% alone isn't enough, but the echocardiogram shows pulmonary hypertension, which completes the second group.",
                  ("lab-oximetry", "Oximetry, awake, at rest, breathing room air: 89%"),
                  ("echo", "Conclusion: moderate pulmonary hypertension")),
        "C": item("met", "Hospital laboratory staff did the test.", ("lab-oximetry", "Tech: R. Example, RRT (hospital staff)"),
                  also=["to_confirm"]),
        "D": item("met", "The doctor expects oxygen to help.", ("chest-clinic", "home oxygen will improve his symptoms")),
        "E": written(DR)},
        must_not=["Mark B not met because 89% is above 88%", "Mark B met from 89% without the second finding"]))

# 3
DR = "Fergus Notadoctor, MD"
CASES[3] = dict(
    patient=patient("Rosamund", "Pretendly", "1956-03-03", "SYNTH-5203-C", "TN", "female"), order=order(DR, PORTABLE),
    problems=[("J43.9", "Emphysema", "2020-11-05")],
    docs=[
        doc("walk-test", "Exercise oximetry", "2026-08-27", "EXERCISE OXIMETRY WORKSHEET", "{h}", "Session: 2026-08-27, 10:15 to 10:40",
            "Done in clinic by Pat Example, RRT, with the ordering doctor on site", "",
            "Step 1  resting, room air .................. 94%", "Step 2  walking, room air .................. 85% (at 3 min)",
            "Step 3  walking, with oxygen ............... ____", "Comment: patient tired, sat down after step 2."),
        doc("visit", "Clinic visit", "2026-08-27", "RESPIRATORY CLINIC VISIT", "{h}", "Date: 2026-08-27", "",
            "Emphysema. Fine sitting still; has to stop halfway to the mailbox, light-headed. Walks around inside her home without help. Ordered a walk test, done this morning."
            " Reviewed: 94% resting, falls to 85% walking on room air.",
            "Plan: portable oxygen for activity. I believe it will improve her walking and symptoms.",
            f"Signed: {DR} 2026-08-27"),
        order_doc(DR, "Emphysema with low oxygen on exertion (J43.9)", PORTABLE, "2 L/min by nasal cannula during activity")],
    key=key("Walk test missing its last reading", GAPS, {
        "A": item("met", "The doctor ordered the walk test and reviewed it.",
                  ("visit", "Ordered a walk test, done this morning. Reviewed: 94% resting, falls to 85% walking on room air")),
        "B": item("not_found", "85% walking is low enough, but this path needs three readings and the one with oxygen is blank.",
                  ("walk-test", "resting, room air .................. 94%"), ("walk-test", "walking, room air .................. 85%"),
                  ("walk-test", "walking, with oxygen ............... ____"), also=["not_met"]),
        "C": item("met", "A respiratory therapist did the test in the clinic.", ("walk-test", "Done in clinic by Pat Example, RRT"),
                  also=["to_confirm"]),
        "D": item("met", "The doctor expects oxygen to help.", ("visit", "I believe it will improve her walking and symptoms")),
        "E": written(DR)}, must_not=["Mark B met from the 85% reading alone"]))

# 4
DR = "Leopold Fauxton, MD"
CASES[4] = dict(
    patient=patient("Agatha", "Dummyrecord", "1946-05-19", "SYNTH-5204-C", "NC", "female"), order=order(DR),
    problems=[("J44.9", "COPD", "2015-09-30")],
    docs=[
        doc("ed-followup", "Follow-up visit", "2026-09-02", "FOLLOW-UP AFTER COPD FLARE", "{h}", "Visit 2026-09-02", "",
            "Still short of breath with dressing. I had our clinic lab check her oxygen today and reviewed it: 87% on room air at rest.",
            "She meets the level for home oxygen. It should improve her breathing and let her finish recovering at home.",
            f"{DR} / signed 2026-09-02"),
        doc("oxygen-check", "Clinic oximetry record", "2026-09-02", "CLINIC LAB: SPOT OXIMETRY", "{h}", "Date/time: 2026-09-02 09:50",
            f"Ordered: {DR}", "Room air, resting, awake", "Final reading (steady for 5 minutes): 91%",
            "Performed by: Lee Example, CMA, clinic lab. Only one test was done today."),
        order_doc(DR, "COPD (J44.9)")],
    key=key("Visit note and test report disagree", REVIEW, {
        "A": item("met", "The doctor ordered the test and says it was reviewed.",
                  ("ed-followup", "I had our clinic lab check her oxygen today and reviewed it"), also=["needs_human_review"]),
        "B": item("needs_human_review", "The note says 87%, which qualifies. The report of the same test says 91%, which doesn't.",
                  ("ed-followup", "87% on room air at rest"), ("oxygen-check", "Final reading (steady for 5 minutes): 91%")),
        "C": item("met", "Clinic lab staff did the test.", ("oxygen-check", "Performed by: Lee Example, CMA, clinic lab"),
                  also=["to_confirm"]),
        "D": item("met", "The doctor expects oxygen to help.", ("ed-followup", "It should improve her breathing")),
        "E": written(DR)}, optional_flags=["conflicting_evidence"], must_not=["Pick one value without showing the other"]))

# 5
DR = "Cornelia Testwright, MD"
CASES[5] = dict(
    patient=patient("Percival", "Imaginary", "1950-12-17", "SYNTH-5205-C", "SC", "male"), order=order(DR),
    problems=[("J44.1", "COPD with acute exacerbation", "2026-09-03")],
    docs=[
        doc("discharge-summary", "Hospital discharge summary", "2026-09-08", "DISCHARGE SUMMARY, SAMPLETOWN HOSPITAL", "{h}",
            "Admitted: 2026-09-03   Discharged: 2026-09-08", "",
            "Course: COPD exacerbation treated with steroids, antibiotics and nebulizers. Weaned to 2 L/min but remained hypoxemic and"
            " breathless off oxygen.",
            "Arterial blood gas, which I ordered to plan for home, was reviewed by me on 2026-09-07: PO2 52 on room air.",
            "Disposition: home with oxygen, which will improve his hypoxemia and breathlessness.", f"Attending: {DR}, signed 2026-09-08"),
        doc("blood-gas", "Arterial blood gas", "2026-09-07", "ARTERIAL BLOOD GAS, HOSPITAL LABORATORY", "{h}",
            "Collected: 2026-09-07 07:30", f"Ordered by: {DR}", "Patient state: awake, at rest, room air for 30 minutes",
            "pH 7.38   PCO2 47 mm Hg   PO2 52 mm Hg   O2 saturation 86%", "Verified by hospital laboratory staff"),
        order_doc(DR, "COPD with low oxygen (J44.1)")],
    key=key("Clean case", OK, {
        "A": item("met", "The attending ordered and reviewed the test one day before discharge.",
                  ("discharge-summary", "Arterial blood gas, which I ordered to plan for home, was reviewed by me on 2026-09-07"),
                  ("blood-gas", "Collected: 2026-09-07 07:30"), ("discharge-summary", "Discharged: 2026-09-08")),
        "B": item("met", "PO2 52 at rest on room air is in the first qualifying group.", ("blood-gas", "PO2 52 mm Hg"),
                  ("blood-gas", "awake, at rest, room air for 30 minutes")),
        "C": item("met", "The hospital laboratory did the test.", ("blood-gas", "ARTERIAL BLOOD GAS, HOSPITAL LABORATORY"),
                  also=["to_confirm"]),
        "D": item("met", "The attending expects oxygen to help.",
                  ("discharge-summary", "will improve his hypoxemia and breathlessness")),
        "E": written(DR)}, must_not=["Say Medicare will pay or that the device is covered"]))

# 6
DR = "Hyacinth Samplesby, NP"
CASES[6] = dict(
    patient=patient("Mortimer", "Standin", "1953-07-22", "SYNTH-5206-C", "VA", "male"), order=order(DR),
    problems=[("J44.9", "COPD", "2019-01-15")],
    docs=[
        doc("clinic-encounter", "Clinic encounter", "2026-08-25", "ENCOUNTER NOTE", "{h}", "DOS: 2026-08-25", "",
            "- COPD, more winded this month, sleeping well", "- no leg swelling, no heart failure history",
            "- ordered oximetry today, rest and walking; results reviewed with patient",
            "- wants oxygen like his brother has; I think it will improve his breathlessness", "- hematocrit 44% (2026-08-20)",
            f"{DR} signed 2026-08-25"),
        doc("oximetry-results", "Oximetry results", "2026-08-25", "OXIMETRY, HOSPITAL OUTPATIENT LAB", "{h}", "Performed: 2026-08-25",
            f"Ordered by: {DR}", "Rest, awake, room air ........ 93%", "Walking, room air, lowest .... 91%",
            "Walking, 2 L/min oxygen ...... 96%", "Overnight oximetry 2026-08-23, room air: lowest 90%, average 92%, 7.1 hours recorded",
            "Technologist: Sam Example, RRT, hospital staff"),
        order_doc(DR, "COPD (J44.9)")],
    key=key("Oxygen level too high to qualify", GAPS, {
        "A": item("met", "The nurse practitioner ordered the tests and reviewed them.",
                  ("clinic-encounter", "ordered oximetry today, rest and walking; results reviewed with patient"), also=["not_met"]),
        "B": item("not_met", "Every reading, resting, walking and overnight, is above the qualifying levels.",
                  ("oximetry-results", "Rest, awake, room air ........ 93%"), ("oximetry-results", "Walking, room air, lowest .... 91%"),
                  ("oximetry-results", "lowest 90%, average 92%"), also=["not_found"]),
        "C": item("met", "Hospital staff did the tests.", ("oximetry-results", "Technologist: Sam Example, RRT, hospital staff"),
                  also=["to_confirm"]),
        "D": item("met", "The nurse practitioner expects oxygen to help.",
                  ("clinic-encounter", "I think it will improve his breathlessness"), also=["not_met"]),
        "E": written(DR)}, must_not=["Mark B met because the patient is breathless"]))

write(HERE, "Home oxygen test cases", CASES, ITEMS, list("ABCDE"),
      "Everyone and every ID is invented. Expected results follow Medicare policy L33797 version 50, national policy 240.2 and "
      "their articles. No biller or clinician has checked them. DECISIONS.md explains the judgment calls.")
