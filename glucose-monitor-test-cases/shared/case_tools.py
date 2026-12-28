"""Shared builder and checker for the test-case folders written after CPAP.

Each folder's build_cases.py describes its patients, notes and expected results. This file turns them into
FHIR R4 bundles, an answer key and a review copy, and checks them. Everything is invented.
Keep this file and everything outside charts/ away from the agent.
"""
import base64
import json
import re

OK, GAPS, REVIEW = "documentation_looks_complete", "gaps_found", "needs_human_review"
STATUSES = {"met", "not_met", "not_found", "needs_human_review"}
HCPCS = "urn:oid:2.16.840.1.113883.6.285"
LEAKS = re.compile(r"test case|answer key|expected result|not_met|not_found|needs_human|L33822|L33797|210\.14|\bLCD\b|\bNCD\b", re.I)


def patient(given, family, born, member, state, sex):
    return dict(given=given, family=family, born=born, member=member, state=state, sex=sex)


def header(p):
    return f"Patient: {p['given']} {p['family']}   DOB: {p['born']}   Member ID: {p['member']}"


def doc(id, title, date, *lines):
    """Lines may contain {h}, which becomes the patient's name, birth date and member ID."""
    return dict(id=id, title=title, date=date, text="\n".join(lines))


def item(status, reason, *evidence, also=(), handoff=False):
    """also: other statuses that count as right. DECISIONS.md says why."""
    return {"status": status, **({"also_accept": list(also)} if also else {}), "reason": reason,
            "evidence": [{"source": s, "quote": q} for s, q in evidence],
            **({"supplier_handoff": True} if handoff else {})}


def key(title, overall, items, flags=(), optional_flags=(), must_not=()):
    return {"title": title, "overall": overall, "items": items, "flags": list(flags),
            **({"optional_flags": list(optional_flags)} if optional_flags else {}), "must_not": list(must_not)}


def bundle(n, case):
    p, order, ref = case["patient"], case["order"], {"reference": "Patient/patient-1"}
    device = order["type"] == "DeviceRequest"
    code = {**({"coding": [{"system": HCPCS, "code": order["hcpcs"]}]} if order.get("hcpcs") else {}), "text": order["text"]}
    request_id = "device-request-1" if device else "service-request-1"
    res = [
        {"resourceType": "Patient", "id": "patient-1", "identifier": [{"system": "urn:example:member-id", "value": p["member"]}],
         "name": [{"family": p["family"], "given": [p["given"]]}], "gender": p["sex"], "birthDate": p["born"],
         "address": [{"state": p["state"], "country": "US"}]},
        {"resourceType": "Coverage", "id": "coverage-1", "status": "active", "beneficiary": ref,
         "type": {"text": "Original Medicare Part B"}, "subscriberId": p["member"], "payor": [{"display": "Medicare"}]},
        {"resourceType": order["type"], "id": request_id, "status": "active", "intent": "order",
         ("codeCodeableConcept" if device else "code"): code, "subject": ref, "authoredOn": order["date"],
         "requester": {"display": order["by"]}}]
    for i, (code10, text, since) in enumerate(case.get("problems", []), 1):
        cs = "http://terminology.hl7.org/CodeSystem/"
        res.append({"resourceType": "Condition", "id": f"condition-{i}",
                    "clinicalStatus": {"coding": [{"system": cs + "condition-clinical", "code": "active"}]},
                    "category": [{"coding": [{"system": cs + "condition-category", "code": "problem-list-item"}]}],
                    "code": {"coding": [{"system": "http://hl7.org/fhir/sid/icd-10-cm", "code": code10}], "text": text},
                    "subject": ref, "recordedDate": since})
    for d in case["docs"]:
        text = d["text"].replace("{h}", header(p))
        res.append({"resourceType": "DocumentReference", "id": d["id"], "status": "current", "type": {"text": d["title"]},
                    "subject": ref, "date": d["date"] + "T12:00:00Z",
                    "content": [{"attachment": {"contentType": "text/plain", "title": d["title"],
                                                "data": base64.b64encode(text.encode()).decode()}}]})
    return {"resourceType": "Bundle", "id": f"case-{n:02d}", "type": "collection",
            "entry": [{"fullUrl": f"urn:example:{r['resourceType']}:{r['id']}", "resource": r} for r in res]}


def overall_status(statuses):
    """to_confirm is a fact only another organization can confirm. It isn't a gap, so it counts like met."""
    statuses = {"met" if s == "to_confirm" else s for s in statuses}
    return REVIEW if "needs_human_review" in statuses else OK if statuses == {"met"} else GAPS


def texts(chart):
    """Every record's readable text, by ID."""
    res = [e["resource"] for e in chart["entry"]]
    out = {r["id"]: base64.b64decode(r["content"][0]["attachment"]["data"]).decode()
           for r in res if r["resourceType"] == "DocumentReference"}
    out.update({r["id"]: r["code"]["text"] for r in res if r["resourceType"] == "Condition"})
    out.update({r["id"]: r.get("code", r.get("codeCodeableConcept"))["text"] for r in res if r["resourceType"].endswith("Request")})
    return out


def check_chart(name, chart):
    res = [e["resource"] for e in chart["entry"]]
    p = next(r for r in res if r["resourceType"] == "Patient")
    requests = [r for r in res if r["resourceType"].endswith("Request")]
    assert len(requests) == 1 and requests[0]["authoredOn"], (name, "needs one dated order")
    ident = [p["name"][0]["given"][0] + " " + p["name"][0]["family"], p["birthDate"], p["identifier"][0]["value"]]
    for r in res:
        if r["resourceType"] != "DocumentReference":
            continue
        text = texts(chart)[r["id"]]
        assert all(i in text for i in ident), (name, r["id"], "patient details missing")
        assert "{" not in text, (name, r["id"], "unfilled placeholder")
        assert not LEAKS.search(text), (name, r["id"], LEAKS.search(text))
        # Five digits in a row could be a licensed procedure code. NPIs are ten zeros.
        assert not re.search(r"(?<![\d-])\d{5}(?![\d-])|\b\d{4}[TFU]\b", text), (name, r["id"], "possible CPT code")
        assert r["date"][:10] <= requests[0]["authoredOn"], (name, r["id"], "record is later than the order")


def check_key(name, chart, k, graded):
    found = texts(chart)
    for i, v in k["items"].items():
        assert v["status"] in STATUSES, (name, i)
        for e in v["evidence"]:
            assert e["quote"] in found[e["source"]], (name, i, e)
        assert v["evidence"] or v["status"] != "met", (name, i, "met without evidence")
    statuses = {i: k["items"][i]["status"] for i in graded}
    assert overall_status(statuses.values()) == k["overall"], (name, "overall doesn't follow from the items")
    for i in graded:
        for other in k["items"][i].get("also_accept", []):
            assert other in STATUSES | {"to_confirm"}, (name, i, other)
            assert overall_status({**statuses, i: other}.values()) == k["overall"], (name, i, other, "changes the overall")


def write(folder, title, cases, items, graded, intro):
    """items: {"A": "short name"}. graded: the items that decide the overall result."""
    charts = folder / "charts"
    charts.mkdir(exist_ok=True)
    label = lambda s: s.replace("_", " ")
    review, keys = [f"# {title}: review copy", "", intro, ""], {}
    for n, case in cases.items():
        name, k, b = f"case_{n:02d}", case["key"], bundle(n, case)
        check_chart(name, b)
        check_key(name, b, k, graded)
        assert set(k["items"]) == set(items), (name, "items don't line up")
        keys[name] = k
        (charts / f"{name}.json").write_text(json.dumps(b, indent=2) + "\n")
        o, p = case["order"], case["patient"]
        review += [f"## Case {n}: {k['title']}", "", f"**Expected result:** {label(k['overall'])}", "",
                   f"**Order:** {o['text']}, {o['date']}. **State:** {p['state']}", "",
                   "| Item | Status | Why |", "| --- | --- | --- |"]
        review += [f"| {i}. {items[i]} | {label(v['status'])}{' (handoff)' if v.get('supplier_handoff') else ''}"
                   + (f" (also accept: {', '.join(map(label, v['also_accept']))})" if "also_accept" in v else "")
                   + f" | {v['reason']} |" for i, v in k["items"].items()] + [""]
        for head, field in (("Must flag", "flags"), ("May flag", "optional_flags")):
            if k.get(field):
                review += [f"**{head}:** " + ", ".join(map(label, k[field])), ""]
        if k["must_not"]:
            review += ["**Must not:**", ""] + [f"- {m}" for m in k["must_not"]] + [""]
        if case.get("problems"):
            review += ["**Problem list:** " + ", ".join(t for _, t, _ in case["problems"]), ""]
        for d in case["docs"]:
            review += [f"**{d['title']}** (`{d['id']}`)", "", "```", d["text"].replace("{h}", header(p)), "```", ""]
    (folder / "answer_key.json").write_text(json.dumps(keys, indent=2) + "\n")
    (folder / "review-copy.md").write_text("\n".join(review))
    print(f"{folder.name}: {len(cases)} cases written, all checks pass")
