"""Read a FHIR bundle into plain records the agent can search, open and quote."""

import base64
import json
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .dates import dates_in, parse_date
from .errors import ToolError
from .text import html_to_text

DATE_FIELDS = ("authoredOn", "effectiveDateTime", "performedDateTime", "onsetDateTime", "recordedDate",
               "issued", "date", "created")


@dataclass(frozen=True)
class Record:
    id: str
    type: str
    title: str
    date: date | None
    text: str
    # Which of the patient's own identifiers this record does and doesn't contain.
    identity_found: list[str] = field(default_factory=list)
    identity_missing: list[str] = field(default_factory=list)

    @property
    def identity_confirmed(self) -> bool:
        return not self.identity_missing


def _flatten(value, path="") -> list[str]:
    """Write structured data as 'path: value' lines, so any resource type can be read and quoted."""
    if isinstance(value, dict):
        return [line for k, v in value.items() for line in _flatten(v, f"{path}.{k}" if path else k)]
    if isinstance(value, list):
        return [line for i, v in enumerate(value) for line in _flatten(v, f"{path}[{i}]" if len(value) > 1 else path)]
    return [f"{path}: {value}"]


def _attachments(resource: dict) -> tuple[dict, list[str]]:
    """Decode attached documents. Returns the resource without the encoded data, plus the texts."""
    resource, texts = json.loads(json.dumps(resource)), []
    for content in resource.get("content", []) if isinstance(resource.get("content"), list) else []:
        attachment = content.get("attachment", {})
        if "data" not in attachment:
            continue
        data, kind = attachment.pop("data"), attachment.get("contentType", "text/plain")
        if not kind.startswith("text/"):
            texts.append(f"[Attachment of type {kind} could not be read. A person should check it.]")
            continue
        text = base64.b64decode(data).decode("utf-8", errors="replace")
        texts.append(html_to_text(text) if "html" in kind else text)
    return resource, texts


def _title(resource: dict) -> str:
    for name in ("type", "code", "codeCodeableConcept", "medicationCodeableConcept", "category"):
        concept = resource.get(name)
        concept = concept[0] if isinstance(concept, list) and concept else concept
        if isinstance(concept, dict):
            coding = (concept.get("coding") or [{}])[0]
            label = concept.get("text") or coding.get("display") or coding.get("code")
            if label:
                return label
    return resource["resourceType"]


class Chart:
    def __init__(self, bundle: dict):
        resources = [entry["resource"] for entry in bundle.get("entry", [])]
        self.patients = [r for r in resources if r["resourceType"] == "Patient"]
        self.resources = {f"{r['resourceType']}/{r['id']}": r for r in resources}
        self.records = {rid: self._record(rid, r) for rid, r in self.resources.items()}

    @classmethod
    def load(cls, path: Path) -> "Chart":
        return cls(json.loads(Path(path).read_text()))

    def _record(self, rid: str, resource: dict) -> Record:
        plain, texts = _attachments(resource)
        found, missing = self._identity(resource, texts)
        dated = next((parse_date(resource[f]) for f in DATE_FIELDS if isinstance(resource.get(f), str)), None)
        return Record(rid, resource["resourceType"], _title(resource), dated,
                      "\n".join(_flatten(plain) + texts), found, missing)

    def _identity(self, resource: dict, texts: list[str]) -> tuple[list[str], list[str]]:
        """Check that a record belongs to this patient.

        A document filed in a chart can still be about someone else, so its own text must
        contain the patient's name, birth date and an identifier. A document that simply
        omits one also fails. That is deliberately cautious: it sends the record to a person.
        """
        if len(self.patients) != 1:
            return [], ["the chart does not contain exactly one patient"]
        patient = self.patients[0]
        if resource is patient:
            return ["is the patient record"], []
        if not texts:
            reference = next((resource[k].get("reference") for k in ("subject", "patient", "beneficiary")
                              if isinstance(resource.get(k), dict)), None)
            linked = reference == f"Patient/{patient['id']}"
            return (["linked to the patient record"], []) if linked else ([], ["link to the patient record"])
        body = "\n".join(texts)
        words = set(re.findall(r"\w+", body.casefold()))
        names = [w for n in patient.get("name", [])[:1]
                 for part in [*n.get("given", [])[:1], n.get("family", "")] for w in re.findall(r"\w+", part.casefold())]
        ids = [i["value"] for i in patient.get("identifier", []) if i.get("value")]
        checks = {
            "name": bool(names) and set(names) <= words,
            "birth date": parse_date(patient.get("birthDate")) in dates_in(body),
            "patient identifier": any(re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", body) for i in ids),
        }
        return [k for k, ok in checks.items() if ok], [k for k, ok in checks.items() if not ok]

    def get(self, record_id: str) -> Record:
        if record_id not in self.records:
            raise ToolError(f"No chart record has the id {record_id!r}. Use an id returned by search_chart.")
        return self.records[record_id]

    def order(self, order_id: str | None = None) -> tuple[str, date]:
        """The order being checked, and its date. Any FHIR request type counts, not just devices."""
        orders = {rid: r for rid, r in self.resources.items()
                  if r["resourceType"].endswith("Request") and r.get("status", "active") == "active"}
        if order_id:
            orders = {rid: r for rid, r in orders.items() if rid == order_id}
        if len(orders) != 1:
            raise ValueError(f"Expected one active order, found {sorted(orders)}. Name the one to check.")
        (rid, _), = orders.items()
        if not self.records[rid].date:
            raise ValueError(f"{rid} has no date, so the policy version cannot be chosen.")
        return rid, self.records[rid].date

    def search(self, words: str | None, record_type: str | None, start: date | None, end: date | None) -> list[dict]:
        terms = [w.casefold() for w in re.findall(r"\w+", words or "")]
        hits = []
        for record in self.records.values():
            if record_type and record_type.casefold() not in f"{record.type} {record.title}".casefold():
                continue
            if (start or end) and not (record.date and (start or date.min) <= record.date <= (end or date.max)):
                continue
            body = f"{record.title}\n{record.text}"
            matched = [t for t in terms if t in body.casefold()]
            if terms and not matched:
                continue
            lines = [line for line in body.split("\n") if any(t in line.casefold() for t in matched)]
            hits.append({"record_id": record.id, "title": record.title,
                         "filed_date": record.date and record.date.isoformat(),
                         "words_matched": matched, "matching_lines": lines[:4]})
        return sorted(hits, key=lambda h: -len(h["words_matched"]))
