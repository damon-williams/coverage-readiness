from datetime import date

import httpx
import pytest

from coverage_agent.cms import CmsClient
from coverage_agent.errors import NeedsLicense, ToolError
from coverage_agent.policy import PART_SIZE, split_sections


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


def client(tmp_path, handler, token=None):
    return CmsClient(tmp_path, token, httpx.Client(transport=httpx.MockTransport(handler)))


def test_client_follows_pages_and_then_uses_its_cache(tmp_path):
    calls = []

    def handler(request):
        calls.append(request)
        page = request.url.params.get("next_token")
        return httpx.Response(200, json={"meta": {"next_token": "" if page else "two"}, "data": [{"n": 2 if page else 1}]})

    cms = client(tmp_path, handler)
    assert cms.get("some/list") == cms.get("some/list") == [{"n": 1}, {"n": 2}]
    assert len(calls) == 2


def test_license_refusal_is_clear_and_token_stays_out_of_urls_and_cache(tmp_path):
    with pytest.raises(NeedsLicense):
        client(tmp_path, lambda r: httpx.Response(401)).get("data/lcd")
    seen = []

    def handler(request):
        seen.append(request)
        return httpx.Response(200, json={"meta": {}, "data": []})

    client(tmp_path, handler, token="SECRET").get("data/lcd", lcdid=1)
    assert seen[0].headers["authorization"] == "Bearer SECRET" and "SECRET" not in str(seen[0].url)
    assert not any("SECRET" in f.name + f.read_text() for f in tmp_path.iterdir())
