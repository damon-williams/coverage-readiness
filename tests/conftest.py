"""An invented service with invented rules. Nothing here resembles a real Medicare policy."""

import base64
import html

import pytest

from coverage_agent.chart import Chart
from coverage_agent.index import PolicyIndex
from coverage_agent.policy import PolicyLibrary
from coverage_agent.tools import Toolbox

RULES = """<p>A levitating footrest is covered when all of the following are met:</p><ul>
<li>The in-person visit takes place before the tilt test, and within 6 months of the order.</li>
<li>The tilt score is greater than or equal to 20 with at least 40 readings; or,</li>
<li>The tilt score is from 10 to 19 with at least 12 readings and dizziness is documented.</li>
<li>The supplier trains the patient on the footrest&#39;s \u201chover\u201d mode.</li></ul>"""
VISIT = """OFFICE VISIT
Patient: Robin Sample   DOB: 04/02/1950   Member ID: T-100
Date of visit: 2025-01-10
Patient reports dizziness on standing."""
TEST = """TILT TEST
Patient: Robin Sample   DOB: 1950-04-02   Member ID: T-100
Date of test: January 20, 2025
Tilt score: 22
Readings: 55"""


class FakeCms:
    """Serves policy rows from memory, in the same shape as the CMS API."""

    def __init__(self):
        self.lcd = {
            5: {"rev_eff_date": "06/01/2025", "rev_end_date": "N/A", "indication": html.escape(RULES)},
            # There is no version 4: real version numbers have gaps.
            3: {"rev_eff_date": "01/01/2024", "rev_end_date": "05/31/2025", "indication": html.escape(RULES)},
            2: {"rev_eff_date": "01/01/2020", "rev_end_date": "12/31/2023",
                "indication": "&lt;p&gt;The old rules said something entirely different about footrests.&lt;/p&gt;"},
        }
        self.ncd = {}

    def get(self, path, refresh=False, **params):
        if path == "data/lcd":
            return [self.lcd[params["ver"]]] if params["ver"] in self.lcd else []
        if path == "data/ncd":
            return [self.ncd[params["ncdver"]]] if params["ncdver"] in self.ncd else []
        if path == "data/lcd/related-documents":
            return [{"r_article_id": 70001, "r_lcd_id": None}]
        return []


def document(id, text, date="2025-01-20", type="Note"):
    return {"resourceType": "DocumentReference", "id": id, "type": {"text": type}, "date": f"{date}T12:00:00Z",
            "subject": {"reference": "Patient/p"},
            "content": [{"attachment": {"contentType": "text/plain", "data": base64.b64encode(text.encode()).decode()}}]}


def bundle(*documents):
    return {"resourceType": "Bundle", "entry": [{"resource": r} for r in [
        {"resourceType": "Patient", "id": "p", "identifier": [{"value": "T-100"}], "birthDate": "1950-04-02",
         "name": [{"given": ["Robin"], "family": "Sample"}]},
        {"resourceType": "DeviceRequest", "id": "order", "status": "active", "authoredOn": "2025-02-01",
         "codeCodeableConcept": {"text": "Levitating footrest", "coding": [{"code": "Z9001"}]},
         "subject": {"reference": "Patient/p"}},
        *documents]]}


@pytest.fixture
def index():
    index = PolicyIndex(":memory:")
    index.create()
    index.add(id="L90001", kind="LCD", number=90001, version=5, title="Levitating Footrests", effective="2025-06-01")
    index.add(id="A70001", kind="Article", number=70001, version=1, title="Levitating Footrests - Policy Article")
    index.add(id="L90002", kind="LCD", number=90002, version=1, title="Heated Umbrellas", retired="2024-01-01")
    index.add_states("L90001", ["Ohio", "Texas"])
    index.add_codes("L90001", {"Z9001": "Footrest, hovering, any type"})
    return index


@pytest.fixture
def library(index):
    return PolicyLibrary(FakeCms(), index)


@pytest.fixture
def make_box(index, library):
    def make(*documents, approver=lambda *_: {"approved": True, "comment": ""}):
        documents = documents or (document("visit", VISIT, "2025-01-10"), document("test", TEST))
        return Toolbox(Chart(bundle(*documents)), index, library, approver)
    return make
