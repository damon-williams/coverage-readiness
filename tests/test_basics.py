"""Text, dates, comparisons and status rules."""

from datetime import date
from decimal import Decimal as D

import pytest

from coverage_agent.compare import compare_dates, compare_gap, compare_number, read_date, read_number
from coverage_agent.dates import add, dates_in, parse_date
from coverage_agent.errors import ToolError
from coverage_agent.rules import counted, overall_status, requirement_status
from coverage_agent.text import find_quote, html_to_text


def test_double_escaped_html_becomes_readable_text():
    raw = "&lt;p&gt;The patient&#39;s score&lt;&sol;p&gt;&lt;ul&gt;&lt;li&gt;is 5 &amp;lt; 10&lt;&sol;li&gt;&lt;/ul&gt;"
    assert html_to_text(raw) == "The patient's score\n- is 5 < 10"


def test_quotes_forgive_only_whitespace_and_lookalike_characters():
    source = "The footrest\u2019s \u201chover\u201d mode \u2013 used\n  daily"
    span = find_quote("footrest's \"hover\" mode - used daily", source, "doc")
    assert source[span.start:span.end].endswith("used\n  daily")
    for bad in ("Footrest's \"hover\" mode", "hover mode used daily", "footrest's ... daily"):
        with pytest.raises(ToolError):
            find_quote(bad, source, "doc")


def test_rejected_quote_says_where_it_diverged():
    with pytest.raises(ToolError, match='matches up to: "The score is"'):
        find_quote("The score is high", "The score is low", "doc")


@pytest.mark.parametrize("text", ["2025-03-04", "2025-03-04T12:00:00Z", "03/04/2025", "March 4, 2025", "Mar 4 2025"])
def test_date_formats(text):
    assert parse_date(text) == date(2025, 3, 4)


def test_non_dates_are_ignored():
    assert parse_date("N/A") is None and dates_in("2025-13-45 and 12/34/2025") == []


def test_calendar_months_not_thirty_day_blocks():
    assert add(date(2025, 1, 31), 1, "months") == date(2025, 2, 28)
    assert compare_gap("gap_at_most", date(2025, 1, 1), date(2025, 7, 1), 6, "months") == "true"
    assert compare_gap("gap_at_most", date(2025, 1, 1), date(2025, 7, 2), 6, "months") == "false"
    with pytest.raises(ToolError, match="earlier date first"):
        compare_gap("gap_at_most", date(2025, 7, 1), date(2025, 1, 1), 6, "months")


def test_same_day_is_not_before():
    day = date(2025, 1, 1)
    assert (compare_dates("date_before", day, day), compare_dates("date_on_or_before", day, day)) == ("false", "true")


@pytest.mark.parametrize("check, value, limits, expected", [
    ("number_at_least", "10", ["10"], "true"), ("number_above", "10", ["10"], "false"),
    ("number_at_least", "9.7", ["10"], "borderline"), ("number_at_least", "9.4", ["10"], "false"),
    ("number_at_least", "9.7", ["10.0"], "false"),  # the limit is just as precise, so no doubt
    ("number_at_most", "10.4", ["10"], "borderline"), ("number_in_range", "19.4", ["10", "19"], "borderline"),
    ("number_in_range", "19.6", ["10", "19"], "false"), ("number_in_range", "10", ["10", "19"], "true"),
])
def test_number_checks(check, value, limits, expected):
    assert compare_number(check, D(value), [D(x) for x in limits]) == expected


def test_values_must_be_written_in_their_quote():
    assert read_number("8", "score 8") == 8 and read_number("12", "at least twelve weeks") == 12
    assert read_date("2025-01-20", "Date of test: January 20, 2025") == date(2025, 1, 20)
    for value, quote in (("8", "score 18"), ("8", "score 8.5"), ("1234", "code Z1234"), ("about 8", "about 8")):
        with pytest.raises(ToolError):
            read_number(value, quote)
    with pytest.raises(ToolError):
        read_date("2025-01-21", "Date of test: January 20, 2025")


M, N, F, R, C = "met", "not_met", "not_found", "needs_human_review", "to_confirm"


@pytest.mark.parametrize("options, expected", [
    ([[M, M]], M), ([[M, N]], N), ([[M, F]], F), ([[F, R]], R),
    ([[N, F]], N),            # a failed condition settles its option, whatever else is open
    ([[N], [M, M]], M),       # one good option is enough
    ([[N], [M, F]], F),       # the second option could still succeed, so this is not a failure
    ([[N], [M, N]], N), ([[R], [N]], R), ([[R], [M]], M),
    ([[M, C]], C), ([[F, C]], F), ([[N, C]], N), ([[R, C]], R),  # a real problem is never hidden by one to confirm
    ([[N], [M, C]], C), ([[C], [M]], M), ([[C], [R]], R),
])
def test_options_combine(options, expected):
    assert requirement_status(options) == expected


def test_overall():
    assert overall_status([M, M]) == "documentation_looks_complete"
    assert overall_status([M, F]) == overall_status([M, N]) == "gaps_found"
    assert overall_status([M, F, R]) == R
    assert overall_status([M, C]) == "documentation_looks_complete"
    assert overall_status([C, F]) == overall_status([C, N]) == "gaps_found"
    assert overall_status([C, R]) == R


def test_only_silence_about_an_outside_fact_is_excused():
    assert counted(F, "the tilt lab") == C
    assert counted(F, None) == F
    assert [counted(s, "the tilt lab") for s in (M, N, R)] == [M, N, R]
