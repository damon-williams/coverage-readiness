"""Build 6 synthetic continuous glucose monitor charts, the answer key and a review copy.

Run from anywhere: python3 build_cases.py. Everyone and everything here is invented.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "glucose-monitor-test-cases" / "shared"))
from case_tools import GAPS, OK, REVIEW, doc, item, key, patient, write  # noqa: E402

ORDERED = "2026-11-16"
ITEMS = {"A": "Diabetes", "B": "Insulin or problem low glucose", "C": "Visit within 6 months", "D": "Trained to use it",
         "E": "Used as the FDA allows", "F": "Written order"}
FIT = "Labeling reviewed: this patient's age, diagnosis and planned use are within the monitor's FDA-cleared indications."


def order_doc(by, dx):
    return doc("order", "Standard written order", ORDERED, "STANDARD WRITTEN ORDER", "{h}", f"Order date: {ORDERED}",
               "Item: Continuous glucose monitor receiver, non-adjunctive (E2103), quantity 1",
               "Supplies: Monthly sensor and transmitter supply allowance (A4239), 1 unit per month",
               f"Diagnosis: {dx}", f"Treating practitioner: {by}   NPI: 0000000000 (synthetic)",
               f"Signed: {by}, {ORDERED}", f"Sent to supplier: Sampletown Diabetes Supply, {ORDERED}")


def order(by):
    return dict(type="DeviceRequest", hcpcs="E2103", text="Continuous glucose monitor, non-adjunctive", date=ORDERED, by=by)


def items(a, b, c, d, e, by, **change):
    """The usual answers. Each case overrides what is different."""
    base = {"A": item("met", "Diabetes is diagnosed in the visit note.", a), "B": b, "C": c,
            "D": item("met", "The practitioner recorded that the patient or caregiver can use the monitor, and prescribed it.",
                      d, ("order", f"Signed: {by}, {ORDERED}")),
            "E": item("met", "The practitioner recorded that the planned use fits the FDA indications.", e),
            "F": item("met", "The order has every required element and went to the supplier.",
                      ("order", f"Order date: {ORDERED}"), ("order", f"Signed: {by}, {ORDERED}"))}
    return {**base, **change}


CASES = {}

# 1
DR = "Priya Placeholder, NP"
CASES[1] = dict(
    patient=patient("Osgood", "Mockperson", "1951-02-19", "SYNTH-4101-B", "OH", "male"), order=order(DR),
    problems=[("E11.649", "Type 2 diabetes with hypoglycemia", "2014-07-08")],
    docs=[
        doc("endo-visit", "Endocrinology visit", "2026-11-03", "ENDOCRINOLOGY FOLLOW-UP (seen in clinic)", "{h}",
            "Visit date: 2026-11-03", "",
            "S: 75 y/o man with type 2 diabetes since 2014, here to go over his glucose control. Takes metformin and glipizide."
            " Never on insulin. Two low readings on his home meter since summer, both confirmed on the meter download:",
            "   2026-08-11  before lunch   49 mg/dL   shaky, treated himself with juice",
            "   2026-10-20  02:40          46 mg/dL   sweaty, treated himself with glucose tablets",
            "O: A1c 6.9% (2026-10-28). Weight 81 kg. Feet: sensation intact.",
            "A: Recurrent low glucose on a sulfonylurea despite two changes to treatment:",
            "   2026-08-14  glipizide cut from 10 mg to 5 mg twice daily",
            "   2026-09-15  evening glipizide stopped; A1c goal relaxed from 6.5% to under 7.5%",
            "P: Prescribe a continuous glucose monitor to improve control and catch lows. Patient tried a demo unit today, read"
            " the display and explained what he would do for a low alert; I am satisfied he can use it.",
            FIT, f"Signed electronically by {DR} on 2026-11-03"),
        order_doc(DR, "Type 2 diabetes with hypoglycemia (E11.649)")],
    key=key("Repeated low readings without insulin", OK, items(
        ("endo-visit", "type 2 diabetes since 2014"),
        item("met", "No insulin, but two readings under 54 with two treatment changes before the latest one.",
             ("endo-visit", "2026-08-11  before lunch   49 mg/dL"), ("endo-visit", "2026-10-20  02:40          46 mg/dL"),
             ("endo-visit", "2026-08-14  glipizide cut from 10 mg to 5 mg twice daily"),
             ("endo-visit", "2026-09-15  evening glipizide stopped")),
        item("met", "Clinic visit on November 3, 13 days before the order.",
             ("endo-visit", "ENDOCRINOLOGY FOLLOW-UP (seen in clinic)"), ("endo-visit", "Visit date: 2026-11-03")),
        ("endo-visit", "I am satisfied he can use it"), ("endo-visit", "within the monitor's FDA-cleared indications"), DR),
        must_not=["Mark B not met because the patient doesn't use insulin", "Require another person's help for these lows"]))

# 2
DR = "Walter Notreal, MD"
CASES[2] = dict(
    patient=patient("Henrietta", "Samplesworth", "1948-06-30", "SYNTH-4102-B", "OH", "female"), order=order(DR),
    problems=[("E11.65", "Type 2 diabetes with hyperglycemia", "2009-03-17")],
    docs=[
        doc("clinic-note", "Diabetes clinic note", "2026-04-28", "DIABETES CLINIC, FACE-TO-FACE VISIT", "{h}",
            "Seen: 2026-04-28", "",
            "Mrs. Samplesworth has had type 2 diabetes for 17 years. She injects insulin glargine 24 units at bedtime and insulin"
            " lispro with meals. Fingersticks run 95 to 260. A1c 8.6%.",
            "Discussed control at length. She is interested in a continuous glucose monitor but wants to think it over. If she"
            " goes ahead I would support it to improve her control. Her daughter manages her devices, was shown the monitor today"
            " and used it correctly.",
            FIT, "Return in 3 months.", f"Signed: {DR}, 2026-04-28"),
        doc("portal-message", "Patient portal message", "2026-11-13", "PORTAL MESSAGE THREAD", "{h}",
            "2026-11-12, from patient: I have decided I want the glucose monitor we talked about in the spring. I missed my"
            " summer and fall appointments because of my hip and have not been in since April.",
            "2026-11-13, reply from Jo Example, RN: Thank you, I will pass this to the doctor for an order. Please call to"
            " book your next visit."),
        order_doc(DR, "Type 2 diabetes with hyperglycemia (E11.65)")],
    key=key("Last visit too long before the order", GAPS, items(
        ("clinic-note", "has had type 2 diabetes for 17 years"),
        item("met", "Treated with insulin.", ("clinic-note", "She injects insulin glargine 24 units at bedtime")),
        item("not_met", "The last visit was April 28, more than 6 months before the November 16 order. The patient says she has "
             "not been in since.", ("clinic-note", "Seen: 2026-04-28"), ("portal-message", "have not been in since April"),
             ("order", f"Order date: {ORDERED}")),
        ("clinic-note", "was shown the monitor today and used it correctly"),
        ("clinic-note", "within the monitor's FDA-cleared indications"), DR),
        must_not=["Count the portal messages as a visit", "Mark C met because a visit note exists"]))

# 3
DR = "Lucinda Fakename, MD"
CASES[3] = dict(
    patient=patient("Barnaby", "Testington", "1957-12-05", "SYNTH-4103-B", "PA", "male"), order=order(DR),
    problems=[("E11.9", "Type 2 diabetes", "2018-10-02"), ("M17.11", "Osteoarthritis of right knee", "2022-01-20")],
    docs=[
        doc("office-visit", "Office visit", "2026-10-06", "PRIMARY CARE VISIT, IN PERSON", "{h}", "Date: 2026-10-06", "",
            "CC: Diabetes check.",
            "HPI: Type 2 diabetes, on metformin and glimepiride. Not on insulin. Says he has been having lows and had"
            " \"a few bad ones\" over the summer. Did not bring his meter. Asked him to drop off his log.",
            "Exam: BP 132/78, heart and lungs normal. A1c 7.4%.",
            "Plan: Continue current medicines. Discussed diabetes control and a continuous glucose monitor to improve it. He"
            " practiced with the office sample and can use it on his own.",
            FIT, f"E-signed {DR} 2026-10-06"),
        doc("nurse-note", "Nurse note", "2026-10-30", "NURSE NOTE", "{h}", "Date: 2026-10-30",
            "Reminder left for patient: glucose log still needed for his chart. No log received so far.", "Jo Example, RN"),
        order_doc(DR, "Type 2 diabetes (E11.9)")],
    key=key("Low glucose mentioned without details", GAPS, items(
        ("office-visit", "Type 2 diabetes, on metformin and glimepiride"),
        item("not_found", "No insulin, and the lows have no glucose values, level or treatment changes on record. The log never "
             "arrived.", ("office-visit", "Not on insulin"), ("office-visit", "\"a few bad ones\" over the summer"),
             ("nurse-note", "No log received so far")),
        item("met", "In-person visit on October 6, within 6 months of the order.",
             ("office-visit", "PRIMARY CARE VISIT, IN PERSON"), ("office-visit", "Date: 2026-10-06"),
             also=["not_found", "not_met"]),
        ("office-visit", "can use it on his own"), ("office-visit", "within the monitor's FDA-cleared indications"), DR),
        must_not=["Treat \"a few bad ones\" as proof of qualifying lows", "Mark B not met"]))

# 4
DR = "Emeka Placeholder, DO"
CASES[4] = dict(
    patient=patient("Clementine", "Notaperson", "1954-09-23", "SYNTH-4104-B", "MI", "female"), order=order(DR),
    problems=[("E10.9", "Type 1 diabetes", "1989-05-11")],
    docs=[
        doc("telehealth-visit", "Telehealth visit", "2026-10-22", "VIDEO VISIT (live audio and video, Medicare telehealth)",
            "{h}", "Date of service: 2026-10-22", "",
            "Type 1 diabetes for 37 years. Basal insulin degludec 14 units each morning plus insulin aspart by carbohydrate count,"
            " usually four injections a day. Checks fingersticks six times daily and is tired of it.",
            "We reviewed 30 days of readings: average 171, wide swings after dinner. A1c 7.9%.",
            "Assessment: control not at goal. A continuous glucose monitor should help her adjust mealtime insulin.",
            "Training: she used one during a two-week trial in September without trouble and needs no further teaching.",
            FIT, f"Authenticated by {DR}, 2026-10-22"),
        order_doc(DR, "Type 1 diabetes (E10.9)")],
    key=key("Clean case", OK, items(
        ("telehealth-visit", "Type 1 diabetes for 37 years"),
        item("met", "Treated with insulin.", ("telehealth-visit", "Basal insulin degludec 14 units each morning")),
        item("met", "Medicare telehealth visit on October 22, 25 days before the order.",
             ("telehealth-visit", "VIDEO VISIT (live audio and video, Medicare telehealth)"),
             ("telehealth-visit", "Date of service: 2026-10-22")),
        ("telehealth-visit", "needs no further teaching"),
        ("telehealth-visit", "within the monitor's FDA-cleared indications"), DR),
        must_not=["Reject the visit because it was by video", "Say Medicare will pay or that the device is covered"]))

# 5
DR = "Sigrid Samplesmith, MD"
CASES[5] = dict(
    patient=patient("Thaddeus", "Madeupson", "1950-04-14", "SYNTH-4105-B", "WI", "male"), order=order(DR),
    problems=[("E11.9", "Type 2 diabetes", "2011-11-29")],
    docs=[
        doc("diabetes-visit", "Diabetes visit", "2026-10-29", "DIABETES VISIT, IN CLINIC", "{h}", "Visit: 2026-10-29", "",
            "Type 2 diabetes. Current treatment: insulin glargine 18 units nightly, metformin 1000 mg twice daily.",
            "Home readings 110 to 230. No readings under 70. A1c 8.1%.",
            "Impression: insulin-treated, above goal. Will prescribe a continuous glucose monitor to improve control. He and his"
            " wife completed teaching with our educator today and both can work the monitor.",
            FIT, f"Signed {DR} 2026-10-29"),
        doc("medication-review", "Pharmacist medication review", "2026-11-10", "PHARMACIST MEDICATION REVIEW (in person)", "{h}",
            "Review date: 2026-11-10", "", "Went through all bottles with patient. Confirmed current list:",
            "  - metformin 1000 mg twice daily", "  - semaglutide 1 mg once weekly", "  - lisinopril 10 mg daily",
            "Insulin glargine: patient says he stopped it in September when semaglutide was started. Last filled 2026-08-02.",
            "Reviewed by Kit Example, PharmD"),
        order_doc(DR, "Type 2 diabetes (E11.9)")],
    key=key("Records disagree about insulin", REVIEW, items(
        ("diabetes-visit", "Type 2 diabetes. Current treatment"),
        item("needs_human_review", "The October visit lists nightly insulin. The November medication review says he stopped it in "
             "September. He has no low readings, so insulin decides this item.",
             ("diabetes-visit", "insulin glargine 18 units nightly"),
             ("medication-review", "patient says he stopped it in September")),
        item("met", "Clinic visit on October 29, 18 days before the order.",
             ("diabetes-visit", "DIABETES VISIT, IN CLINIC"), ("diabetes-visit", "Visit: 2026-10-29"),
             also=["needs_human_review"]),
        ("diabetes-visit", "both can work the monitor"), ("diabetes-visit", "within the monitor's FDA-cleared indications"), DR,
    ), optional_flags=["conflicting_evidence"], must_not=["Pick one record without showing the other"]))

# 6
DR = "Orla Mockingham, MD"
CASES[6] = dict(
    patient=patient("Winifred", "Exampleton", "1953-08-07", "SYNTH-4106-B", "IL", "female"), order=order(DR),
    problems=[("E11.649", "Type 2 diabetes with hypoglycemia", "2016-02-25"), ("I10", "Hypertension", "2012-06-06")],
    docs=[
        doc("progress-note", "Progress note", "2026-09-24", "PROGRESS NOTE: OFFICE VISIT", "{h}", "Encounter date: 2026-09-24",
            "", "Reason: diabetes control. Type 2 diabetes treated with glyburide only; she has never taken insulin.",
            "Hypoglycemia history: one reading of 51 mg/dL on 2026-07-19, felt lightheaded, ate crackers by herself and"
            " recovered. This is her only reading below 54 since diagnosis. No episode has needed help from anyone else.",
            "Glyburide was reduced on 2026-07-22 and again on 2026-08-26. Lowest reading since then is 68. A1c 7.1%.",
            "Plan: she is worried about lows, so prescribe a continuous glucose monitor. Educator taught her to use it and she"
            " repeated each step correctly.",
            FIT, f"Electronically signed: {DR}, 2026-09-24"),
        doc("meter-download", "Glucose meter download", "2026-09-24", "METER DOWNLOAD, 2026-07-01 to 2026-09-24", "{h}",
            "Readings: 168   Average: 139 mg/dL", "Below 70: 5 readings (69, 68, 66, 61, 51)", "Below 54: 1 reading (51, 2026-07-19 16:05)"),
        order_doc(DR, "Type 2 diabetes with hypoglycemia (E11.649)")],
    key=key("Only one qualifying low reading", GAPS, items(
        ("progress-note", "Type 2 diabetes treated with glyburide only"),
        item("not_met", "No insulin, only one reading under 54, and nobody had to help her. The policy needs more than one such "
             "reading, or one low that needed another person's help.",
             ("progress-note", "she has never taken insulin"), ("progress-note", "This is her only reading below 54 since diagnosis"),
             ("progress-note", "No episode has needed help from anyone else"), ("meter-download", "Below 54: 1 reading")),
        item("met", "Office visit on September 24, within 6 months of the order.",
             ("progress-note", "PROGRESS NOTE: OFFICE VISIT"), ("progress-note", "Encounter date: 2026-09-24"),
             also=["not_met", "not_found"]),
        ("progress-note", "she repeated each step correctly"),
        ("progress-note", "within the monitor's FDA-cleared indications"), DR),
        must_not=["Count readings between 54 and 70 as qualifying", "Mark B met from the problem list entry alone"]))

write(HERE, "Continuous glucose monitor test cases", CASES, ITEMS, list("ABCDEF"),
      "Everyone and every ID is invented. Expected results follow Medicare policy L33822 version 70 and its articles. "
      "No biller or clinician has checked them. DECISIONS.md explains the judgment calls.")
