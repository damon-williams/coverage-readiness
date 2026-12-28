"""How condition results combine into requirement and overall results. No model involved."""

MET, NOT_MET, NOT_FOUND, REVIEW = "met", "not_met", "not_found", "needs_human_review"
# The chart is silent on a fact only another organization can confirm. Code works this out; the model can't choose it.
CONFIRM = "to_confirm"


def counted(status: str, confirm_with: str | None) -> str:
    """Only silence is excused. A chart that shows the opposite, or conflicts, counts as it always did."""
    return CONFIRM if status == NOT_FOUND and confirm_with else status


def option_status(conditions: list[str]) -> str:
    """Every condition in an option must hold. One failure settles it, whatever else is open."""
    for status in (NOT_MET, REVIEW, NOT_FOUND, CONFIRM):
        if status in conditions:
            return status
    return MET


def requirement_status(options: list[list[str]]) -> str:
    """Any one option is enough. It has failed only when every option has failed."""
    results = [option_status(conditions) for conditions in options]
    for status in (MET, REVIEW, CONFIRM, NOT_FOUND):
        if status in results:
            return status
    return NOT_MET


def overall_status(requirements: list[str]) -> str:
    if REVIEW in requirements:
        return REVIEW
    return "documentation_looks_complete" if all(r in (MET, CONFIRM) for r in requirements) else "gaps_found"
