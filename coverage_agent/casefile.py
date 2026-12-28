"""The saved state of one case, and the rules every requirement and finding must pass.

These rules are the guardrails. They live in code, so no wording in a chart, a policy or the
model's own output can get around them.
"""

from dataclasses import asdict, dataclass, field

from . import rules
from .chart import Chart
from .errors import ToolError
from .policy import Policy
from .schemas import Finding, Flag, Requirement
from .text import find_quote


@dataclass
class Comparison:
    id: str
    check: str
    result: str
    detail: str
    record_ids: list[str]


@dataclass
class CaseFile:
    chart: Chart
    policies: dict[str, Policy] = field(default_factory=dict)  # only those opened in this run
    requirements: dict[str, dict] = field(default_factory=dict)
    findings: dict[str, dict] = field(default_factory=dict)
    comparisons: dict[str, Comparison] = field(default_factory=dict)
    flags: list[dict] = field(default_factory=list)
    searches: list[dict] = field(default_factory=list)  # chart searches made after checklist approval
    opened: list[str] = field(default_factory=list)  # chart records read in full
    policy_id: str | None = None
    checklist_approved: bool = False

    # ---- sources and quotes

    def policy(self, policy_id: str) -> Policy:
        for key, policy in self.policies.items():
            if key.casefold() == policy_id.strip().casefold():
                return policy
        raise ToolError(f"Policy {policy_id!r} has not been opened. Open it with read_policy before quoting it.")

    def policy_quote(self, policy_id: str, quote: str) -> dict:
        policy = self.policy(policy_id)
        span = find_quote(quote, policy.text, policy.id, min_words=4)
        return {"policy_id": policy.id, "version": policy.version, "quote": quote, "start": span.start, "end": span.end}

    def chart_quote(self, record_id: str, quote: str) -> dict:
        record = self.chart.get(record_id)
        span = find_quote(quote, record.text, record_id)
        return {"record_id": record_id, "quote": quote, "start": span.start, "end": span.end}

    # ---- requirements

    def conditions(self) -> dict[str, dict]:
        return {c["id"]: c for r in self.requirements.values() for o in r["options"] for c in o["conditions"]}

    def save_requirement(self, new: Requirement) -> dict:
        if self.checklist_approved:
            raise ToolError("The checklist is approved and locked. Save findings against it instead.")
        if not new.policy_quotes:
            raise ToolError("A requirement needs at least one policy quote.")
        if not new.options or not all(o.conditions for o in new.options):
            raise ToolError("A requirement needs at least one option, and every option at least one condition.")
        if new.replaces and new.replaces not in self.requirements:
            raise ToolError(f"There is no requirement {new.replaces!r} to replace. Saved: {list(self.requirements)}.")
        if any(c.confirm_with and not c.confirm_with.strip() for o in new.options for c in o.conditions):
            raise ToolError("confirm_with must name who can confirm the condition, or be empty.")
        quotes = [self.policy_quote(q.policy_id, q.quote) for q in new.policy_quotes]
        rid = new.replaces or f"R{len(self.requirements) + 1}"
        options = [{"label": option.label, "conditions": [
            {"id": f"{rid}.{chr(97 + i)}.{j}", **condition.model_dump()} for j, condition in enumerate(option.conditions, 1)]}
            for i, option in enumerate(new.options)]
        self.requirements[rid] = {"id": rid, "title": new.title, "responsible": new.responsible, "due": new.due,
                                  "policy_quotes": quotes, "options": options}
        return self.requirements[rid]

    # ---- findings

    def save_finding(self, new: Finding) -> dict:
        if not self.checklist_approved:
            raise ToolError("Findings open after a person approves the checklist. Use ask_person first.")
        condition = self.conditions().get(new.condition_id)
        if not condition:
            raise ToolError(f"There is no condition {new.condition_id!r}. Conditions: {list(self.conditions())}.")
        quotes = [self.chart_quote(e.record_id, e.quote) for e in new.evidence]
        unknown = [c for c in new.comparison_ids if c not in self.comparisons]
        if unknown:
            raise ToolError(f"Unknown comparison ids: {unknown}. Saved: {list(self.comparisons)}.")
        comparisons = [self.comparisons[c] for c in new.comparison_ids]
        self._check_status(new, condition, comparisons, [q["record_id"] for q in quotes])
        saved = {**new.model_dump(), "evidence": quotes}
        if new.status == rules.NOT_FOUND:
            saved["checked"] = self.what_was_checked()
        self.findings[new.condition_id] = saved
        return saved

    def _check_status(self, new: Finding, condition: dict, comparisons: list[Comparison], cited: list[str]):
        results = [c.result for c in comparisons]
        if new.status == rules.NOT_FOUND:
            if cited or comparisons:
                raise ToolError("not_found means the records don't say, so it takes no evidence. If the chart "
                                "shows the opposite use not_met; if it is unclear use needs_human_review.")
            if not self.searches:
                raise ToolError("Search the chart before saving not_found.")
            return
        if new.status == rules.REVIEW:
            return
        # From here on the claim is that the chart settles the question, one way or the other.
        if not cited:
            raise ToolError(f"{new.status} needs a chart quote. If the records don't say, use not_found.")
        records = set(cited) | {r for c in comparisons for r in c.record_ids}
        doubtful = {r: self.chart.get(r).identity_missing for r in sorted(records) if not self.chart.get(r).identity_confirmed}
        if doubtful:
            raise ToolError(f"These records don't match the patient's identity (missing: {doubtful}), so they can't "
                            "settle a condition. Use needs_human_review.")
        if "borderline" in results:
            raise ToolError("A cited comparison is borderline. Use needs_human_review.")
        if condition["needs_comparison"] and not comparisons:
            raise ToolError("This condition needs a comparison. Run compare and cite its id.")
        if new.status == rules.MET and "false" in results:
            raise ToolError("A cited comparison is false, so this can't be met.")
        if new.status == rules.NOT_MET and comparisons and "false" not in results:
            raise ToolError("Every cited comparison is true, so they don't support not_met.")

    def what_was_checked(self) -> dict:
        """Taken from what actually happened in the run, not from the model's account of it."""
        return {"searches": list(self.searches), "records_opened": list(self.opened),
                "records_not_opened": [r for r in self.chart.records if r not in self.opened]}

    # ---- flags

    def save_flag(self, new: Flag) -> dict:
        is_chart = new.source_id in self.chart.records
        located = (self.chart_quote if is_chart else self.policy_quote)(new.source_id, new.quote)
        self.flags.append({**new.model_dump(), "start": located["start"], "end": located["end"]})
        return self.flags[-1]

    def flag_identity(self, record_id: str):
        """Raised by code whenever a doubtful record is opened, so it can't be forgotten."""
        missing = self.chart.get(record_id).identity_missing
        already = any(f["kind"] == "identity_mismatch" and f["source_id"] == record_id for f in self.flags)
        if missing and not already:
            self.flags.append({"kind": "identity_mismatch", "source_id": record_id, "quote": None,
                               "explanation": f"The record does not contain this patient's {', '.join(missing)}."})

    # ---- results

    def report(self) -> dict:
        """Two kinds of item are listed but aren't gaps. Handoffs are still to be done, by someone else or later.
        Items to confirm should already be true, but only another organization can say so."""
        items, counted, missing = [], [], []
        for requirement in self.requirements.values():
            labelled = any(c["confirm_with"] for o in requirement["options"] for c in o["conditions"])
            handoff = rules.is_handoff(requirement["responsible"], requirement["due"], labelled)
            options = [[self._counted(c, handoff) for c in o["conditions"]] for o in requirement["options"]]
            result = rules.requirement_status(options)
            confirm = [] if result == rules.MET else [
                {"text": c["text"], "with": c["confirm_with"]}
                for o, statuses in zip(requirement["options"], options) if rules.NOT_MET not in statuses
                for c, status in zip(o["conditions"], statuses) if status == rules.CONFIRM]
            # Never shown as met: until someone confirms it, the chart still doesn't say.
            status = rules.NOT_FOUND if result == rules.CONFIRM else result
            items.append({"id": requirement["id"], "title": requirement["title"], "status": status, "handoff": handoff,
                          "responsible": requirement["responsible"], "due": requirement["due"], "confirm": confirm})
            if not handoff:
                counted.append(result)
                if result not in (rules.MET, rules.CONFIRM):
                    missing.append(items[-1])
        return {"policy_id": self.policy_id, "overall": rules.overall_status(counted), "items": items,
                "missing": missing, "to_confirm": [c for i in items for c in i["confirm"]],
                "handoffs": [i for i in items if i["handoff"]], "flags": self.flags}

    def _counted(self, condition: dict, handoff: bool) -> str:
        status = self.findings.get(condition["id"], {}).get("status", rules.NOT_FOUND)
        return status if handoff else rules.counted(status, condition["confirm_with"])

    def snapshot(self) -> dict:
        return {"report": self.report(), "requirements": self.requirements, "findings": self.findings,
                "comparisons": {k: asdict(c) for k, c in self.comparisons.items()}}
