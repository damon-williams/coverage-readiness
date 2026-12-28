"""Real open data: the built index, national policies, and the synthetic charts.

Run with:  uv run pytest -m live
Nothing here reads expected results. It checks that the tools can load and read what they are given.
"""

from datetime import date

import pytest

from coverage_agent.chart import Chart
from coverage_agent.cms import KEPT_CODE, CmsClient
from coverage_agent.config import DATA_DIR, ROOT, license_accepted
from coverage_agent.errors import NeedsLicense
from coverage_agent.index import PolicyIndex
from coverage_agent.policy import PolicyLibrary

pytestmark = pytest.mark.live
CHARTS = sorted(ROOT.glob("*/charts/*.json"))


@pytest.fixture(scope="module")
def real():
    index = PolicyIndex(DATA_DIR / "policies.db")
    return index, PolicyLibrary(CmsClient(DATA_DIR / "cms", license_accepted()), index)


def test_index_covers_all_three_kinds(real):
    counts = dict(real[0].db.execute("SELECT kind, count(*) FROM policies GROUP BY kind").fetchall())
    assert counts["NCD"] > 300 and counts["LCD"] > 800 and counts["Article"] > 1900


@pytest.mark.parametrize("words, expected", [
    ("positive airway pressure device", "L33718"), ("home oxygen equipment", "L33797"),
    ("continuous glucose monitor", "L33822"), ("cochlear implant", "50.3"), ("acupuncture back pain", "30.3.3"),
])
def test_ordinary_words_find_the_policy(real, words, expected):
    assert expected in [p["id"] for group in real[0].search(words, None, None) for p in group["policies"]]


def test_national_policy_versions_follow_the_order_date(real):
    old, new = (real[1].open("240.4", d) for d in (date(2004, 1, 1), date(2026, 3, 24)))
    assert old.version < new.version and old.effective <= date(2004, 1, 1)
    assert "&lt;" not in new.text and "<p" not in new.text


def test_local_policy_needs_a_license(real, tmp_path):
    with pytest.raises(NeedsLicense):
        PolicyLibrary(CmsClient(tmp_path), real[0]).open("L33718", date(2026, 3, 24))


needs_license = pytest.mark.skipif(not license_accepted(), reason="license terms not accepted")


@needs_license
@pytest.mark.parametrize("code, expected", [("E0601", "L33718"), ("E1390", "L33797"), ("E2103", "L33822"), ("K0823", "L33789")])
def test_billing_codes_find_the_policy(real, code, expected):
    results = real[0].search(None, code, None)
    assert all(g["code_match"] for g in results) and expected in [p["id"] for g in results for p in g["policies"]]


@needs_license
def test_only_cms_maintained_codes_are_stored(real):
    codes = [r[0] for r in real[0].db.execute("SELECT DISTINCT code FROM codes")]
    assert len(codes) > 1000 and all(KEPT_CODE.fullmatch(c) for c in codes)


@needs_license
@pytest.mark.parametrize("policy_id", ["L33718", "L33797", "L33822", "A52467", "A55426"])
def test_local_policies_open_as_published_by_the_order_date(real, policy_id):
    policy = real[1].open(policy_id, date(2026, 3, 24))
    assert policy.effective <= date(2026, 3, 24) and policy.related and len(policy.text) > 5000
    assert "after" not in " ".join(policy.notes)  # no note about later edits to the wording we show


@pytest.mark.parametrize("path", CHARTS, ids=lambda p: p.stem)
def test_every_chart_loads(path):
    chart = Chart.load(path)
    order_id, order_date = chart.order()
    assert order_date and len(chart.records) >= 6
    assert all("could not be read" not in r.text for r in chart.records.values())
