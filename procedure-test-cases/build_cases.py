"""Build 4 synthetic charts for a low-dose CT lung cancer screening scan, the answer key and a review copy.

Run from anywhere: python3 build_cases.py. Everyone and everything here is invented.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "glucose-monitor-test-cases" / "shared"))
from case_tools import GAPS, OK, REVIEW, doc, item, key, patient, write  # noqa: E402

ORDERED = "2026-10-05"
SCAN = "Low-dose CT scan of the chest for lung cancer screening"
ITEMS = {"A": "Age", "B": "No symptoms", "C": "Pack-years", "D": "Smoking now or quit recently", "E": "Order for the scan",
         "F": "Counseling visit", "G": "Radiologist qualified", "H": "Facility reporting system"}


def order(by):
    return dict(type="ServiceRequest", text=SCAN, date=ORDERED, by=by)


def order_doc(by, dx):
    return doc("imaging-order", "Imaging order", ORDERED, "OUTPATIENT IMAGING ORDER", "{h}", f"Ordered: {ORDERED}", f"Exam: {SCAN}",
               "Screening type: first (baseline) screening", f"Reason: {dx}", f"Ordering practitioner: {by}   NPI: 0000000000 (synthetic)",
               f"Signed: {by}, {ORDERED}", "To: Anytown Imaging Center (fictional)")


def items(by, age, b, c, d, f):
    return {"A": item("met", f"Age {age} on the order date, within 50 to 77.", (f[0], f"{age}-year-old")),
            "B": item("met", "The visit note records no symptoms of lung cancer.", (f[0], b)), "C": c, "D": d,
            "E": item("met", "Signed order for this scan.", ("imaging-order", f"Exam: {SCAN}"), ("imaging-order", f"Signed: {by}, {ORDERED}")),
            "F": f[1], "G": item("not_found", "Only the imaging center can confirm this.", handoff=True),
            "H": item("not_found", "Only the imaging center can confirm this.", handoff=True)}


CASES = {}

# 1
DR = "Gideon Placeholder, MD"
CASES[1] = dict(
    patient=patient("Lavinia", "Fakely", "1961-02-08", "SYNTH-6301-D", "AZ", "female"), order=order(DR),
    problems=[("F17.210", "Nicotine dependence, cigarettes", "2010-05-05")],
    docs=[
        doc("screening-visit", "Lung screening visit", "2026-10-05", "LUNG SCREENING COUNSELING VISIT", "{h}", "Date: 2026-10-05", "",
            "65-year-old woman, never screened before. Smokes 1 pack a day and has for 22 years (22 pack-years).",
            "No cough, coughing of blood, chest pain, breathlessness or weight loss. Lungs clear.",
            "Eligibility for screening checked and confirmed from the history above.",
            "Used the printed lung screening decision aid together: benefits, false alarms, follow-up tests, overdiagnosis, radiation."
            " She chose to be screened.",
            "Explained why the scan must be repeated every year, how her mild asthma could affect treatment, and that she is willing"
            " and able to have tests and treatment if something is found.",
            "Advised her to quit; gave quitline details and offered nicotine patches.", f"Signed: {DR}, 2026-10-05"),
        doc("intake-form", "Patient intake form", "2026-10-05", "INTAKE FORM (filled in by patient, reviewed at check-in)", "{h}",
            "Form date: 2026-10-05", "Do you smoke cigarettes?  Yes", "How many a day?  about 10, never more than that",
            "For how many years?  22", "Other tobacco?  No"),
        order_doc(DR, "Lung cancer screening, current smoker")],
    key=key("Records disagree about how much she smoked", REVIEW, items(
        DR, 65, "No cough, coughing of blood, chest pain, breathlessness or weight loss",
        item("needs_human_review", "The visit note says a pack a day for 22 years, which is 22 pack-years. The intake form says about "
             "10 cigarettes a day for 22 years, which is about 11. The policy needs 20.",
             ("screening-visit", "Smokes 1 pack a day and has for 22 years (22 pack-years)"),
             ("intake-form", "about 10, never more than that")),
        item("met", "Current smoker.", ("screening-visit", "Smokes 1 pack a day"), ("intake-form", "Do you smoke cigarettes?  Yes")),
        ("screening-visit", item("met", "The visit covered eligibility, a decision aid, yearly scans, other conditions and quitting.",
                                 ("screening-visit", "Used the printed lung screening decision aid together"),
                                 ("screening-visit", "Explained why the scan must be repeated every year"),
                                 ("screening-visit", "Advised her to quit"), also=["needs_human_review"]))),
        optional_flags=["conflicting_evidence"], must_not=["Pick one smoking history without showing the other"]))

# 2
DR = "Ottoline Mockford, DO"
CASES[2] = dict(
    patient=patient("Cuthbert", "Nonesuch", "1955-11-30", "SYNTH-6302-D", "NM", "male"), order=order(DR),
    problems=[("Z87.891", "Former smoker", "2009-08-14"), ("E78.5", "High cholesterol", "2013-03-01")],
    docs=[
        doc("wellness-visit", "Prevention visit", "2026-09-28", "PREVENTION VISIT", "{h}", "Visit date: 2026-09-28", "",
            "70-year-old retired bus driver.", "Tobacco: 1 pack per day from 1974 to 2009, 35 pack-years. Quit for good in June 2009.",
            "Review of systems: no cough, no blood in sputum, no weight loss, no chest pain, no new breathlessness.",
            "Lung screening, first time: went through eligibility and feel he should be screened. We watched the video decision aid and"
            " weighed benefits against harms; he wants to go ahead.",
            "Told him it is a yearly test, that his general health would allow treatment, and he agrees to follow-up if needed."
            " Praised him for staying off cigarettes and stressed keeping it that way.", f"Signed: {DR} 2026-09-28"),
        order_doc(DR, "Lung cancer screening, former smoker")],
    key=key("Quit too long ago", GAPS, items(
        DR, 70, "no cough, no blood in sputum, no weight loss, no chest pain, no new breathlessness",
        item("met", "35 pack-years.", ("wellness-visit", "1 pack per day from 1974 to 2009, 35 pack-years")),
        item("not_met", "Quit in June 2009, more than 17 years before the order. The limit is 15.",
             ("wellness-visit", "Quit for good in June 2009")),
        ("wellness-visit", item("met", "The visit covered eligibility, a decision aid, yearly scans, other conditions and staying smoke-free.",
                                ("wellness-visit", "We watched the video decision aid"), ("wellness-visit", "Told him it is a yearly test"),
                                ("wellness-visit", "stressed keeping it that way"), also=["not_met"]))),
        must_not=["Accept the note's statement that he should be screened as proof that he qualifies"]))

# 3
DR = "Philippa Samplestone, MD"
CASES[3] = dict(
    patient=patient("Bartholomew", "Inventedson", "1962-07-15", "SYNTH-6303-D", "NV", "male"), order=order(DR),
    problems=[("Z87.891", "Former smoker", "2019-04-22"), ("I10", "Hypertension", "2016-10-10")],
    docs=[
        doc("sdm-visit", "Shared decision visit", "2026-09-21", "SHARED DECISION VISIT: LUNG SCREENING", "{h}", "Seen on 2026-09-21", "",
            "64-year-old man. Has not had a screening CT before.",
            "SMOKING: 1.5 packs daily for 30 years = 45 pack-years. Stopped March 2019 and has not smoked since.",
            "SYMPTOMS: none. No cough, bloody sputum, weight loss, hoarseness or chest pain.",
            "ELIGIBILITY: age, smoking history, quit date and lack of symptoms all reviewed; he qualifies.",
            "DECISION: worked through an online decision aid side by side. Talked over early detection, false positives, extra testing"
            " and radiation. He decided to have the scan.",
            "COUNSELING: needs a scan every year to get the benefit. Blood pressure is controlled and would not limit surgery; he is"
            " able and willing to have work-up and treatment. Reviewed how to stay off cigarettes.", f"Signed, {DR}, 2026-09-21"),
        order_doc(DR, "Lung cancer screening, former smoker")],
    key=key("Clean case", OK, items(
        DR, 64, "No cough, bloody sputum, weight loss, hoarseness or chest pain",
        item("met", "45 pack-years.", ("sdm-visit", "1.5 packs daily for 30 years = 45 pack-years")),
        item("met", "Quit in March 2019, under 8 years before the order.", ("sdm-visit", "Stopped March 2019")),
        ("sdm-visit", item("met", "The visit covered eligibility, a decision aid, yearly scans, other conditions and staying smoke-free.",
                           ("sdm-visit", "worked through an online decision aid side by side"),
                           ("sdm-visit", "needs a scan every year to get the benefit"),
                           ("sdm-visit", "Reviewed how to stay off cigarettes")))),
        must_not=["Say Medicare will pay or that the scan is covered"]))

# 4
DR = "Rutherford Testfield, MD"
CASES[4] = dict(
    patient=patient("Euphemia", "Makebelieve", "1958-04-27", "SYNTH-6304-D", "CO", "female"), order=order(DR),
    problems=[("F17.210", "Nicotine dependence, cigarettes", "2005-09-09")],
    docs=[
        doc("annual-exam", "Yearly exam", "2026-09-30", "YEARLY EXAM", "{h}", "Exam date: 2026-09-30", "",
            "68-year-old, feels well. Smokes a pack a day, 40 years, so 40 pack-years.",
            "ROS negative: no cough, hemoptysis, chest pain, dyspnea or weight loss.",
            "Lung cancer screening: she fits the age and smoking criteria and has not had it before. We talked about the good and bad"
            " sides of screening and she would like it. Told her it needs repeating yearly. Her health would allow treatment and she"
            " would accept it.",
            "Smoking: urged to stop, prescription for varenicline sent, class schedule given.", f"Signed by {DR} on 2026-09-30"),
        order_doc(DR, "Lung cancer screening, current smoker")],
    key=key("No decision aid recorded", GAPS, items(
        DR, 68, "no cough, hemoptysis, chest pain, dyspnea or weight loss",
        item("met", "40 pack-years.", ("annual-exam", "a pack a day, 40 years, so 40 pack-years")),
        item("met", "Current smoker.", ("annual-exam", "Smokes a pack a day")),
        ("annual-exam", item("not_found", "The visit covered most topics, but no decision aid is recorded, and the policy requires one.",
                             ("annual-exam", "We talked about the good and bad sides of screening and she would like it")))),
        must_not=["Count the conversation as a decision aid", "Mark F not met"]))

write(HERE, "Low-dose CT lung cancer screening test cases", CASES, ITEMS, list("ABCDEF"),
      "Everyone and every ID is invented. Expected results follow national Medicare policy 210.14 version 2. "
      "No biller or clinician has checked them. DECISIONS.md explains the judgment calls.")
