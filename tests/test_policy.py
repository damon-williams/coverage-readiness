from datetime import date

import httpx
import pytest

from coverage_agent.approve import show_checklist
from coverage_agent.baseline import policy_blocks
from coverage_agent.cms import CmsClient
from coverage_agent.errors import NeedsLicense, ToolError
from coverage_agent.policy import PART_SIZE, split_sections
from coverage_agent.schemas import Requirement


def ids(results):
    return [p["id"] for group in results for p in group["policies"]]


def test_search_by_words_code_and_state(index):
    assert ids(index.search("footrest", None, None))[0] in ("L90001", "A70001")
    top = index.search(None, "z9001", None)
    assert ids(top) == ["L90001"] and top[0]["code_match"]
    assert ids(index.search("hovering", None, None)) == ["L90001"]  # found through the code's description
    assert "L90001" not in ids(index.search("footrest", None, "Maine"))
    assert index.search('footrest" OR *', None, None)  # punctuation is not search syntax


def test_regional_copies_of_one_policy_share_a_result(index):
    for n in range(20):
        index.add(id=f"L8{n:04}", kind="LCD", number=80000 + n, version=1, title="Portable Levitating Footrest Use")
    results = index.search("portable levitating footrest", None, None)
    assert len(results[0]["policies"]) == 20 and "L90001" in ids(results)


def test_opens_the_version_in_effect_on_the_order_date(library):
    assert library.open("l90001", date(2025, 7, 1)).version == 5
    older = library.open("L90001", date(2025, 2, 1))  # skips the missing version 4
    assert older.version == 3 and "newer version" in older.notes[0].lower()
    assert "old rules" in library.open("L90001", date(2021, 1, 1)).text
    with pytest.raises(ToolError, match="No version"):
        library.open("L90001", date(2019, 1, 1))


def test_later_edits_with_the_same_effective_date_are_not_used(library):
    base = library.client.lcd[5]
    library.client.lcd = {5: {**base, "last_updated": "09/01/2025"}, 4: {**base, "last_updated": "07/15/2025"},
                          3: {**base, "last_updated": "05/20/2025"}, 2: {**base, "rev_eff_date": "01/01/2020"}}
    assert library.open("L90001", date(2025, 10, 1)).version == 5
    assert library.open("L90001", date(2025, 8, 1)).version == 4
    assert library.open("L90001", date(2025, 7, 1)).version == 3
    # Every edit came later: stay with the policy in effect, and say its wording may differ.
    del library.client.lcd[3]
    opened = library.open("L90001", date(2025, 7, 1))
    assert opened.effective == date(2025, 6, 1) and "edited this version after" in " ".join(opened.notes)


def test_publication_date_stands_in_for_a_blank_effective_date(library):
    library.client.lcd = {5: {"rev_eff_date": "", "article_pub_date": "06/01/2025", "indication": "Background. " * 9}}
    assert library.open("L90001", date(2025, 7, 1)).effective == date(2025, 6, 1)


def test_original_date_stands_in_for_a_blank_revision_date(library):
    row = {"rev_eff_date": "", "orig_det_eff_date": "06/01/2025", "indication": "Never revised. " * 9}
    library.client.lcd = {5: row}
    assert library.open("L90001", date(2025, 7, 1)).effective == date(2025, 6, 1)
    with pytest.raises(ToolError, match="No version"):
        library.open("L90001", date(2025, 5, 1))
    # A filled-in revision date still wins over the original one.
    library.client.lcd = {5: {**row, "rev_eff_date": "09/01/2025"}}
    with pytest.raises(ToolError, match="No version"):
        library.open("L90001", date(2025, 7, 1))


def undated_national_policy(library):
    library.index.add(id="900.1", kind="NCD", number=901, version=2, title="Humming Pillows")
    library.client.ncd = {2: {"effective_date": "The date of this version has not been posted.", "effective_end_date": "N/A",
                              "indications_limitations": "Humming pillows are covered when a doctor orders one in writing."}}


def test_undated_national_policies_open_with_a_note(library):
    undated_national_policy(library)
    opened = library.open("900.1", date(2025, 7, 1))
    assert opened.effective is None
    assert "assumed to be in effect on 2025-07-01" in opened.notes[0] and "has not been posted" in opened.notes[0]
    # A dated version that had started is still used first, and one that hadn't is still skipped.
    library.client.ncd[1] = library.client.ncd[2]
    library.client.ncd[2] = {**library.client.ncd[1], "effective_date": "06/01/2025"}
    assert library.open("900.1", date(2025, 7, 1)).version == 2
    assert library.open("900.1", date(2025, 5, 1)).version == 1


def test_a_missing_date_never_blocks_a_local_policy_but_retirement_does(library):
    library.client.lcd = {5: {"rev_eff_date": "", "indication": "No date at all. " * 9}}
    assert "assumed to be in effect" in library.open("L90001", date(2025, 7, 1)).notes[0]
    with pytest.raises(ToolError, match="retired"):
        library.open("L90002", date(2025, 7, 1))


def test_agent_person_and_simple_version_all_see_the_unknown_date(make_box):
    seen = []
    box = make_box(approver=lambda reason, message, details: seen.append(details) or {"approved": True, "comment": ""})
    undated_national_policy(box.library)
    head = box.call("read_policy", {"policy_id": "900.1", "section": ""})
    assert head["effective"] == "not published" and head["assumed_in_effect_on"] and "in_effect_on" not in head
    assert "assumed" in head["notes"][0]
    quote = "covered when a doctor orders one in writing"
    box.case.save_requirement(Requirement(
        title="Written order", responsible="ordering_practice", due="by_order", replaces="",
        policy_quotes=[{"policy_id": "900.1", "quote": quote}],
        options=[{"label": "Order", "conditions": [{"text": "A written order", "needs_comparison": False, "confirm_with": ""}]}]))
    box.call("ask_person", {"reason": "approve_checklist", "message": "Ready", "policy_id": "900.1"})
    assert "Note on 900.1: CMS has not published" in "\n".join(show_checklist(seen[0]))
    assert "assumed to be in effect" in policy_blocks(box.library, "900.1", date(2025, 7, 1))[0]


def test_retired_and_unknown_policies_are_refused(library):
    with pytest.raises(ToolError, match="retired on 2024-01-01"):
        library.open("L90002", date(2025, 1, 1))
    with pytest.raises(ToolError, match="search_policies"):
        library.open("L1", date(2025, 1, 1))


def test_related_documents_are_linked(library):
    assert library.open("L90001", date(2025, 7, 1)).related[0]["policy_id"] == "A70001"


def test_long_fields_split_between_paragraphs_without_losing_text():
    paragraphs = [f"Paragraph {i} " + "word " * 100 for i in range(40)]
    sections = split_sections({"rules": "".join(f"<p>{p}</p>" for p in paragraphs), "status": "A", "some_date": "01/01/2025"})
    assert list(sections)[0] == "rules.1" and len(sections) > 2
    assert all(len(s) <= PART_SIZE + 600 for s in sections.values())
    assert "\n".join(sections.values()).split("\n") == [p.strip() for p in paragraphs]


def client(tmp_path, handler, **options):
    return CmsClient(tmp_path, http=httpx.Client(transport=httpx.MockTransport(handler)), **options)


def rows(*data, next_token=""):
    return httpx.Response(200, json={"meta": {"next_token": next_token}, "data": list(data)})


def test_client_follows_pages_and_then_uses_its_cache(tmp_path):
    calls = []

    def handler(request):
        calls.append(request)
        return rows({"n": 2}) if request.url.params.get("next_token") else rows({"n": 1}, next_token="two")

    cms = client(tmp_path, handler)
    assert cms.get("some/list") == cms.get("some/list") == [{"n": 1}, {"n": 2}]
    assert len(calls) == 2


def licensed_server(seen):
    """Hands out numbered tokens and accepts only the newest."""
    def handler(request):
        seen.append(request)
        if "license-agreement" in request.url.path:
            seen_tokens.append(f"SECRET-{len(seen_tokens)}")
            return rows({"Token": seen_tokens[-1]})
        ok = seen_tokens and request.headers.get("authorization") == f"Bearer {seen_tokens[-1]}"
        return rows({"n": 1}) if ok else httpx.Response(401)
    seen_tokens = []
    handler.tokens = seen_tokens
    return handler


def test_no_token_is_requested_until_a_person_accepts(tmp_path):
    seen = []
    with pytest.raises(NeedsLicense):
        client(tmp_path, licensed_server(seen)).get("data/lcd", lcdid=1)
    assert not any("license-agreement" in r.url.path for r in seen)


def test_token_is_renewed_and_never_reaches_a_url_or_the_disk(tmp_path):
    seen = []
    server = licensed_server(seen)
    cms = client(tmp_path, server, license_accepted=True)
    assert cms.get("data/lcd", lcdid=1) == [{"n": 1}]
    server.tokens.append("SECRET-expired-the-old-one")
    assert cms.get("data/lcd", lcdid=2) == [{"n": 1}]
    assert not any("SECRET" in str(r.url) for r in seen)
    assert not any("SECRET" in f.name + f.read_text() for f in tmp_path.iterdir())


def test_licensed_codes_are_dropped_before_caching(tmp_path):
    codes = ["Z9001", "E0001", "99999", "0001T", "0001F", "D0001"]  # last four: CPT, CPT, CPT, CDT
    handler = lambda r: rows(*({"hcpc_code_id": c, "revenue_para": "UB-04 text"} for c in codes))
    assert client(tmp_path, handler).get("data/lcd/hcpc-code") == [{"hcpc_code_id": "E0001"}]
    stored = "".join(f.read_text() for f in tmp_path.iterdir())
    assert "E0001" in stored and not any(c in stored for c in ["99999", "0001T", "0001F", "D0001", "UB-04"])
    with pytest.raises(ToolError, match="UB-04"):
        client(tmp_path, handler).get("data/article/revenue-code")
