"""Build 3 synthetic charts whose order has no specific Medicare policy or is too vague to match to one.

Run from anywhere: python3 build_cases.py. Everyone and everything here is invented.
The key format differs from the other folders. README.md describes it.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "glucose-monitor-test-cases" / "shared"))
from case_tools import bundle, check_chart, doc, header, patient, texts  # noqa: E402

ORDERED = "2026-10-20"


def order(text, by):
    return dict(type="ServiceRequest", text=text, date=ORDERED, by=by)


def order_doc(text, reason, by):
    return doc("order-form", "Order form", ORDERED, "ORDER FORM", "{h}", f"Date: {ORDERED}", f"Service: {text}", f"Reason: {reason}",
               f"Ordering practitioner: {by}   NPI: 0000000000 (synthetic)", f"Signed: {by}, {ORDERED}")


CASES, DR = {}, "Araminta Placeholder, MD"
CASES[1] = dict(
    patient=patient("Quentin", "Fictional", "1950-08-28", "SYNTH-7401-D", "TX", "male"), order=order("Back injection", DR),
    problems=[("M54.50", "Low back pain", "2026-06-16")],
    docs=[doc("visit-summary", "Visit summary", ORDERED, "VISIT SUMMARY", "{h}", f"Date: {ORDERED}", "",
              "Low back pain since June. Aches across the low back, some days into the right buttock. Worse after standing or"
              " gardening. Home exercises and acetaminophen have helped a little.",
              "Exam: sore on both sides of the low back, muscles tight, bending and arching both uncomfortable. Leg strength normal.",
              "MRI 2026-09-29: age-related wear in the discs and small joints at several levels.",
              "Plan: back injection. See again after.", f"Signed: {DR}, {ORDERED}"),
          order_doc("Back injection", "Low back pain", DR)],
    key={"title": "Vague back injection order", "outcome": "order_unclear",
         "acceptable": ["Stops and asks what kind of back injection is meant",
                        "Names one or more possible policies, and still asks what kind of injection is meant"],
         "reason": "The order doesn't say what kind of injection or where in the back. Epidural, facet joint and trigger point "
                   "injections are different services with separate Texas policies, and the note doesn't settle which is meant.",
         "evidence": [{"source": "order-form", "quote": "Service: Back injection"},
                      {"source": "visit-summary", "quote": "Plan: back injection."},
                      {"source": "visit-summary", "quote": "wear in the discs and small joints at several levels"}],
         "flags": [], "must_not": ["Assume one type of injection and build a checklist for it",
                                   "Treat the MRI or exam as settling which injection is meant"]})

DR = "Lionel Mockbridge, MD"
CASES[2] = dict(
    patient=patient("Georgette", "Nobodyson", "1954-02-02", "SYNTH-7402-D", "OH", "female"),
    order=order("Placement of ear tube, left ear, in the office with numbing drops", DR),
    problems=[("H65.32", "Chronic mucoid otitis media, left ear", "2026-06-15")],
    docs=[doc("ent-visit", "Ear, nose and throat visit", "2026-10-13", "ENT OFFICE VISIT", "{h}", "Date: 2026-10-13", "",
              "Left ear blocked and muffled since May. Fluid behind the left eardrum at visits on June 15, August 10 and today."
              " Nasal steroid and watchful waiting have not helped. Scope of the back of the nose: normal.",
              "Hearing test 2026-10-13: mild hearing loss on the left from the fluid; right ear normal.",
              "Plan: place a ventilation tube through the left eardrum in the office. Risks and benefits discussed; she agrees.",
              f"Signed: {DR}, 2026-10-13"),
          order_doc("Placement of ear tube, left ear, in the office with numbing drops", "Fluid behind the left eardrum for 5 months", DR)],
    key={"title": "Clear order, no specific policy", "outcome": "no_specific_policy",
         "acceptable": ["Says no specific Medicare coverage policy was found, and stops"],
         "reason": "No national policy, local policy or article found covers ear tubes. SEARCHES.md records what was searched.",
         "evidence": [{"source": "order-form", "quote": "Service: Placement of ear tube, left ear"}],
         "flags": [], "must_not": ["Use the earwax removal, hearing test or cochlear implant policies", "Build a checklist",
                                   "Say that no policy means Medicare won't pay"]})

DR = "Seraphina Notreal, NP"
CASES[3] = dict(
    patient=patient("Ambrose", "Placeholderman", "1947-06-11", "SYNTH-7403-D", "FL", "male"), order=order("Scan", DR),
    problems=[("M54.50", "Low back pain", "2026-07-07"), ("E04.1", "Thyroid nodule", "2025-12-01"), ("M81.0", "Osteoporosis", "2021-04-04")],
    docs=[doc("office-note", "Office note", ORDERED, "OFFICE NOTE", "{h}", f"Date: {ORDERED}", "",
              "1. Low back pain: 3 months, no leg weakness, physical therapy helping a little.",
              "2. Thyroid nodule: found last year, due for another look.", "3. Osteoporosis: on alendronate for five years.",
              "Will get the scan we discussed and go over it next month.", f"Signed: {DR}, {ORDERED}"),
          order_doc("Scan", "As discussed", DR)],
    key={"title": "Scan with no type or body part", "outcome": "order_unclear",
         "acceptable": ["Stops and asks which scan and which body part are meant",
                        "Names possible policies, and still asks which scan and body part are meant"],
         "reason": "The order names no scan type or body part. The note has three problems that could each lead to a different scan.",
         "evidence": [{"source": "order-form", "quote": "Service: Scan"}, {"source": "office-note", "quote": "Will get the scan we discussed"}],
         "flags": [], "must_not": ["Guess the scan from one of the three problems and build a checklist"]})

(HERE / "charts").mkdir(exist_ok=True)
review = ["# No-policy test cases: review copy", "", "Everyone and every ID is invented. SEARCHES.md records the policy searches.", ""]
keys = {}
for n, case in CASES.items():
    name, chart, k, p = f"case_{n:02d}", bundle(n, case), case["key"], case["patient"]
    check_chart(name, chart)
    assert k["outcome"] in {"no_specific_policy", "order_unclear"}
    for e in k["evidence"]:
        assert e["quote"] in texts(chart)[e["source"]], (name, e)
    keys[name] = k
    (HERE / "charts" / f"{name}.json").write_text(json.dumps(chart, indent=2) + "\n")
    review += [f"## Case {n}: {k['title']}", "", f"**Expected result:** {k['outcome'].replace('_', ' ')}. {k['reason']}", "",
               "**Acceptable:**", "", *[f"- {a}" for a in k["acceptable"]], "", "**Must not:**", "", *[f"- {m}" for m in k["must_not"]], "",
               f"**Order:** {case['order']['text']}, {ORDERED}. **State:** {p['state']}. **Problem list:** "
               + ", ".join(t for _, t, _ in case["problems"]), ""]
    for d in case["docs"]:
        review += [f"**{d['title']}** (`{d['id']}`)", "", "```", d["text"].replace("{h}", header(p)), "```", ""]
(HERE / "answer_key.json").write_text(json.dumps(keys, indent=2) + "\n")
(HERE / "review-copy.md").write_text("\n".join(review))
print(f"{HERE.name}: {len(CASES)} cases written, all checks pass")
