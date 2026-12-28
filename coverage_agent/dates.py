"""Date parsing and arithmetic. Kept apart so every date rule can be tested on its own."""

import calendar
import re
from datetime import date, timedelta

MONTHS = {name.lower(): i for i, name in enumerate(calendar.month_name) if name}
MONTHS |= {name.lower(): i for i, name in enumerate(calendar.month_abbr) if name}
_MONTH = "|".join(sorted(MONTHS, key=len, reverse=True))

PATTERNS = [
    (re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)"), lambda m: (m[1], m[2], m[3])),
    # US order, month first, as CMS and US clinics write it.
    (re.compile(r"(?<!\d)(\d{1,2})/(\d{1,2})/(\d{4})(?!\d)"), lambda m: (m[3], m[1], m[2])),
    (re.compile(rf"\b({_MONTH})\.?\s+(\d{{1,2}}),?\s+(\d{{4}})\b", re.I),
     lambda m: (m[3], MONTHS[m[1].lower()], m[2])),
]


def dates_in(text: str) -> list[date]:
    found = []
    for pattern, parts in PATTERNS:
        for match in pattern.finditer(text):
            try:
                found.append(date(*(int(p) for p in parts(match))))
            except ValueError:
                pass  # looks like a date but isn't one, such as 2026-13-45
    return found


def parse_date(text: str | None) -> date | None:
    """The first date in a string, or None for blanks and placeholders such as N/A."""
    found = dates_in(text or "")
    return found[0] if found else None


def add(day: date, amount: int, unit: str) -> date:
    if unit in ("days", "weeks"):
        return day + timedelta(days=amount * (7 if unit == "weeks" else 1))
    months = day.year * 12 + day.month - 1 + amount * (12 if unit == "years" else 1)
    year, month = divmod(months, 12)
    last = calendar.monthrange(year, month + 1)[1]  # Jan 31 + 1 month is Feb 28 or 29
    return date(year, month + 1, min(day.day, last))
