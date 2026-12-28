"""Every date, number and count comparison. Pure functions; the model never does this arithmetic.

Results are "true", "false" or "borderline". Borderline means the value is written more precisely
than the limit, and rounding it to the limit's precision would flip the answer. For example, 9.7
against "at least 10". Policies rarely say which reading they intend, so a person decides.
"""

import re
from datetime import date
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from .dates import add, dates_in, parse_date
from .errors import ToolError

NUMBER = re.compile(r"(?<![\w.,])\d+(?:,\d{3})*(?:\.\d+)?(?!\d)")
WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen twenty".split())}
WORDS |= {w: (i + 3) * 10 for i, w in enumerate("thirty forty fifty sixty seventy eighty ninety".split())}

NUMBER_CHECKS = {
    "number_at_least": lambda v, lim: v >= lim[0],
    "number_above": lambda v, lim: v > lim[0],
    "number_at_most": lambda v, lim: v <= lim[0],
    "number_below": lambda v, lim: v < lim[0],
    "number_in_range": lambda v, lim: lim[0] <= v <= lim[1],
}


def read_number(value: str, quote: str) -> Decimal:
    """Accept a number only if it is written in the quote, as digits or as a word."""
    try:
        number = Decimal(value.replace(",", "").strip().rstrip("%"))
    except InvalidOperation:
        raise ToolError(f"{value!r} is not a plain number. Give digits only, such as 12 or 12.5.") from None
    written = [Decimal(n.replace(",", "")) for n in NUMBER.findall(quote)]
    written += [Decimal(WORDS[w]) for w in re.findall(r"[a-z]+", quote.lower()) if w in WORDS]
    if number not in written:
        raise ToolError(f"The number {value} does not appear in its quote.")
    return number


def read_date(value: str, quote: str) -> date:
    day = parse_date(value)
    if not day:
        raise ToolError(f"{value!r} is not a date. Use YYYY-MM-DD.")
    if day not in dates_in(quote):
        raise ToolError(f"The date {value} does not appear in its quote.")
    return day


def compare_number(check: str, value: Decimal, limits: list[Decimal]) -> str:
    test = NUMBER_CHECKS[check]
    if check == "number_in_range" and limits[0] > limits[1]:
        raise ToolError("Give the lower limit first, then the upper limit.")
    plain = test(value, limits)
    precision = min(limit.as_tuple().exponent for limit in limits)
    if value.as_tuple().exponent < precision:
        rounded = value.quantize(Decimal(1).scaleb(precision), ROUND_HALF_UP)
        if test(rounded, limits) != plain:
            return "borderline"
    return "true" if plain else "false"


def compare_dates(check: str, first: date, second: date) -> str:
    return str(first < second if check == "date_before" else first <= second).lower()


def compare_gap(check: str, first: date, second: date, amount: int, unit: str) -> str:
    """Is the second date within, or at least, some time after the first? Counts calendar months."""
    if second < first:
        raise ToolError(f"The first date ({first}) is after the second ({second}). Give the earlier date first, "
                        "and use date_before if the order itself is the question.")
    edge = add(first, amount, unit)
    return str(second <= edge if check == "gap_at_most" else second >= edge).lower()
