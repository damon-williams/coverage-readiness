"""How condition results combine into requirement and overall results. No model involved."""

MET, NOT_MET, NOT_FOUND, REVIEW = "met", "not_met", "not_found", "needs_human_review"


def option_status(conditions: list[str]) -> str:
    """Every condition in an option must hold. One failure settles it, whatever else is open."""
    for status in (NOT_MET, REVIEW, NOT_FOUND):
        if status in conditions:
            return status
    return MET


def requirement_status(options: list[list[str]]) -> str:
    """Any one option is enough. It has failed only when every option has failed."""
    results = [option_status(conditions) for conditions in options]
    for status in (MET, REVIEW, NOT_FOUND):
        if status in results:
            return status
    return NOT_MET


def overall_status(requirements: list[str]) -> str:
    if REVIEW in requirements:
        return REVIEW
    return "documentation_looks_complete" if all(r == MET for r in requirements) else "gaps_found"
