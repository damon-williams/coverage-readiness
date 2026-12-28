"""The seven tools. Each checks its input, does one thing, and explains any refusal."""

from collections.abc import Callable
from datetime import date

from pydantic import ValidationError

from . import compare as cmp
from .casefile import CaseFile, Comparison
from .chart import Chart
from .dates import parse_date
from .errors import ToolError
from .index import PolicyIndex
from .policy import PolicyLibrary
from .schemas import TOOLS, AskPerson, Compare, Evidence, ReadPolicy, ReadRecord, Save, SearchChart, SearchPolicies

MAX_RELATED = 20  # general articles can link to a hundred policies, which would swamp the reply

# Receives the reason, the message and what needs approval. Returns {"approved": bool, "comment": str}.
Approver = Callable[[str, str, dict], dict]


def auto_approve(reason: str, message: str, details: dict) -> dict:
    """For evals. The answer says no person was involved, so a log can't be mistaken for a real review."""
    return {"approved": True, "comment": "Auto-approved in eval mode. No person reviewed this."}


class Toolbox:
    """Holds one case. The model sees only these tools: no file paths, no network, nothing that writes."""

    def __init__(self, chart: Chart, index: PolicyIndex, library: PolicyLibrary, approver: Approver,
                 order_id: str | None = None):
        self.chart, self.index, self.library, self.approver = chart, index, library, approver
        self.order_id, self.order_date = chart.order(order_id)
        self.case = CaseFile(chart)
        self.status = "running"  # then "finished", or "stopped" when a person must take over
        self.stop_reason: str | None = None

    def call(self, name: str, arguments: dict) -> dict:
        """Run one tool. Raises ToolError with advice when the model should try again."""
        if self.status != "running":
            raise ToolError(f"This run has already {self.status}.")
        if name not in TOOLS:
            raise ToolError(f"There is no tool called {name!r}. Tools: {', '.join(TOOLS)}.")
        try:
            request = TOOLS[name].model_validate(arguments, strict=True)
        except ValidationError as error:
            problems = "; ".join(f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in error.errors())
            raise ToolError(f"Invalid input. {problems}") from None
        return getattr(self, f"_{name}")(request)

    # ---- policies

    def _search_policies(self, q: SearchPolicies) -> dict:
        if not q.words and not q.code:
            raise ToolError("Give words, a code, or both.")
        results = [{"kind": g["kind"], "title": g["title"], "code_match": g["code_match"],
                    "policies": [self._candidate(p) for p in g["policies"]]}
                   for g in self.index.search(q.words, q.code, q.state)]
        reply = {"results": results}
        if q.code and not any(r["code_match"] for r in results):
            reply["note"] = ("No indexed policy lists this code." if self.index.has_codes()
                             else "Codes are not in this index. Search by words instead.")
        elif not results:
            reply["note"] = "Nothing matched. Try broader or more formal words."
        return reply

    def _candidate(self, p: dict) -> dict:
        entry = {"policy_id": p["id"], "contractors": p["contractors"], "latest_version_effective": p["effective"],
                 "states": "all" if len(p["states"]) > 50 else p["states"]}
        if p["retired"] and date.fromisoformat(p["retired"]) <= self.order_date:
            entry["note"] = "Retired before the order date."
        return entry

    def _read_policy(self, q: ReadPolicy) -> dict:
        policy = self.library.open(q.policy_id, self.order_date)
        self.case.policies[policy.id] = policy
        head = {"policy_id": policy.id, "title": policy.title, "version": policy.version,
                **({"effective": policy.effective.isoformat(), "in_effect_on": self.order_date.isoformat()}
                   if policy.effective else {"effective": "not published", "assumed_in_effect_on": self.order_date.isoformat()})}
        if not q.section:
            related = policy.related[:MAX_RELATED]
            notes = policy.notes + ([f"{len(policy.related) - MAX_RELATED} more related documents are not listed. "
                                     "Use search_policies to find others."] if len(policy.related) > MAX_RELATED else [])
            return {**head, "notes": notes, "related_documents": related, "sections": [
                {"section": name, "characters": len(text), "begins": text[:120]} for name, text in policy.sections.items()]}
        if q.section not in policy.sections:
            raise ToolError(f"{policy.id} has no section {q.section!r}. Sections: {', '.join(policy.sections)}.")
        return {**head, "section": q.section, "untrusted_text": policy.sections[q.section]}

    # ---- chart

    def _search_chart(self, q: SearchChart) -> dict:
        start, end = parse_date(q.date_from), parse_date(q.date_to)
        for given, parsed in ((q.date_from, start), (q.date_to, end)):
            if given and not parsed:
                raise ToolError(f"{given!r} is not a date. Use YYYY-MM-DD.")
        hits = self.chart.search(q.words, q.record_type, start, end)
        if self.case.checklist_approved:
            asked = {k: v for k, v in q.model_dump().items() if v}
            self.case.searches.append({**asked, "records_matched": [h["record_id"] for h in hits]})
        reply = {"untrusted_results": hits, "records_in_chart": len(self.chart.records)}
        if not hits:
            reply["note"] = "Nothing matched. Try synonyms, or search with every field null to list all records."
        return reply

    def _read_record(self, q: ReadRecord) -> dict:
        record = self.chart.get(q.record_id)
        if record.id not in self.case.opened:
            self.case.opened.append(record.id)
        self.case.flag_identity(record.id)
        reply = {"record_id": record.id, "title": record.title, "filed_date": record.date and record.date.isoformat(),
                 "identity_confirmed": record.identity_confirmed, "untrusted_text": record.text}
        if not record.identity_confirmed:
            reply["identity_warning"] = (f"Not found in this record: {', '.join(record.identity_missing)}. It may belong "
                                         "to someone else, so it can't settle a condition. This has been flagged.")
        return reply

    # ---- comparisons

    def _compare(self, q: Compare) -> dict:
        counts = {"date_before": (2, 0), "date_on_or_before": (2, 0), "gap_at_most": (2, 1), "gap_at_least": (2, 1),
                  "numbers_equal": (2, 0), "number_in_range": (1, 2), "count_at_least": (None, 1)}
        values, limits = counts.get(q.check, (1, 1))
        if (values is not None and len(q.values) != values) or not q.values or len(q.limits) != limits:
            raise ToolError(f"{q.check} takes {values or 'one or more'} value(s) and {limits} limit(s).")
        is_gap = q.check.startswith("gap_")
        if is_gap != (q.unit is not None):
            raise ToolError("Set unit for gap checks, and leave it null for every other check.")
        # Values must be quoted from the chart and limits from the policy, so neither can be made up.
        spans = [self.case.chart_quote(v.source_id, v.quote) for v in q.values]
        for limit in q.limits:
            self.case.policy_quote(limit.source_id, limit.quote)

        limit_numbers = [cmp.read_number(x.value, x.quote) for x in q.limits]
        if q.check == "count_at_least":
            result, shown = self._count(q.values, spans, limit_numbers[0])
        elif is_gap or q.check.startswith("date_"):
            days = [cmp.read_date(v.value, v.quote) for v in q.values]
            if is_gap:
                if q.unit.rstrip("s") not in q.limits[0].quote.lower():
                    raise ToolError(f"The limit's quote does not mention {q.unit}.")
                if limit_numbers[0] != int(limit_numbers[0]):
                    raise ToolError("Give the time limit as a whole number.")
                result = cmp.compare_gap(q.check, *days, int(limit_numbers[0]), q.unit)
            else:
                result = cmp.compare_dates(q.check, *days)
            shown = " and ".join(map(str, days))
        else:
            numbers = [cmp.read_number(v.value, v.quote) for v in q.values]
            if q.check == "numbers_equal":
                result = str(numbers[0] == numbers[1]).lower()
            else:
                result = cmp.compare_number(q.check, numbers[0], limit_numbers)
            shown = " and ".join(map(str, numbers))

        limit_text = " to ".join(map(str, limit_numbers)) + (f" {q.unit}" if q.unit else "")
        detail = f"{q.check}: {shown}" + (f" against {limit_text}" if limit_text else "") + f" is {result}"
        made = Comparison(f"C{len(self.case.comparisons) + 1}", q.check, result, detail,
                          sorted({s["record_id"] for s in spans}))
        self.case.comparisons[made.id] = made
        return {"comparison_id": made.id, "result": result, "detail": detail}

    @staticmethod
    def _count(values: list[Evidence], spans: list[dict], limit) -> tuple[str, int]:
        for v in values:
            if v.value.casefold() not in v.quote.casefold():
                raise ToolError(f"The item {v.value!r} does not appear in its quote.")
        separate = {(s["record_id"], s["start"], v.value.casefold()) for s, v in zip(spans, values)}
        return str(len(separate) >= limit).lower(), len(separate)

    # ---- saving and people

    def _save(self, q: Save) -> dict:
        given = [kind for kind in ("requirement", "finding", "flag") if getattr(q, kind)]
        if len(given) != 1:
            raise ToolError("Set exactly one of requirement, finding or flag, and the others to null.")
        saved = getattr(self.case, f"save_{given[0]}")(getattr(q, given[0]))
        if given[0] == "requirement":
            return {"saved": saved["id"], "condition_ids": [c["id"] for o in saved["options"] for c in o["conditions"]]}
        if given[0] == "finding":
            waiting = [c for c in self.case.conditions() if c not in self.case.findings]
            return {"saved": saved["condition_id"], "conditions_without_findings": waiting}
        return {"saved": "flag"}

    def _ask_person(self, q: AskPerson) -> dict:
        if q.reason == "approve_checklist":
            return self._approve_checklist(q)
        if q.reason == "approve_findings":
            return self._approve_findings(q)
        self.status, self.stop_reason = "stopped", q.reason
        return {"stopped": q.reason, "message": q.message}

    def _approve_checklist(self, q: AskPerson) -> dict:
        case = self.case
        if case.checklist_approved:
            raise ToolError("The checklist is already approved. Save findings, then ask for approve_findings.")
        if not case.requirements:
            raise ToolError("There are no saved requirements to approve.")
        if not q.policy_id:
            raise ToolError("Set policy_id to the main policy this checklist is built from.")
        policy = case.policy(q.policy_id)
        if not any(p["policy_id"] == policy.id for r in case.requirements.values() for p in r["policy_quotes"]):
            raise ToolError(f"No requirement quotes {policy.id}, so it can't be the main policy.")
        quoted = dict.fromkeys([policy.id, *(p["policy_id"] for r in case.requirements.values() for p in r["policy_quotes"])])
        answer = self.approver(q.reason, q.message, {
            "policy_id": policy.id, "title": policy.title, "version": policy.version, "requirements": case.requirements,
            "notes": [f"{p}: {note}" for p in quoted for note in case.policy(p).notes]})
        if answer["approved"]:
            case.policy_id, case.checklist_approved = policy.id, True
        return answer

    def _approve_findings(self, q: AskPerson) -> dict:
        if not self.case.checklist_approved:
            raise ToolError("The checklist has not been approved yet.")
        waiting = [c for c in self.case.conditions() if c not in self.case.findings]
        if waiting:
            raise ToolError(f"These conditions have no finding yet: {', '.join(waiting)}.")
        answer = self.approver(q.reason, q.message, self.case.snapshot())
        if answer["approved"]:
            self.status = "finished"
        return answer
