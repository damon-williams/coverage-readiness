"""Checks on the agent's own source code, so these promises can't quietly stop being true."""

import re
from pathlib import Path

from coverage_agent.config import load

ROOT = Path(__file__).resolve().parent.parent
SOURCE = {p.name: p.read_text() for p in (ROOT / "coverage_agent").rglob("*.py")}

SERVICES = r"cpap|apnea|sleep|airway|oxygen|oximet|glucose|insulin|diabet|wheelchair|nebuli"
CODES = r"\b(?:[A-Z]\d{4}|[LA]\d{5}|\d{3}\.\d+)\b"  # billing codes, local policy ids, national policy ids
ANSWERS = r"answer_key|review.copy|build_cases|check_cases|test.cases|reference_checklist"


def test_no_service_rules_or_answers_in_the_agent():
    assert SOURCE
    for name, text in SOURCE.items():
        assert not re.search(SERVICES, text, re.I), name
        assert not re.search(CODES, text), name
        assert not re.search(ANSWERS, text, re.I), name
        assert not re.search(r"^\s*(from|import)\s+evals", text, re.M), name


def test_the_runner_opens_only_charts():
    text = (ROOT / "evals" / "run.py").read_text()
    assert "answer_key" not in text and "reference_checklist" not in text


def test_model_name_comes_only_from_config():
    settings = load()
    assert settings["model"]["name"] and all(v > 0 for v in [*settings["prices"].values(), *settings["limits"].values()])
    assert not any(re.search(r"claude-[a-z]+-\d", text) for text in SOURCE.values())


def test_secrets_and_policy_text_are_ignored_by_git():
    ignored = (ROOT / ".gitignore").read_text().split()
    assert {".env", "data/", "runs/"} <= set(ignored)
