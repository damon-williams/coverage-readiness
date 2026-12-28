"""The one thing no free test can show: that the API accepts our tools. Run it after any change to schemas.py."""

import anthropic
import pytest

from coverage_agent import config
from coverage_agent.schemas import definitions


@pytest.mark.paid
def test_the_api_accepts_all_seven_strict_tools():
    client = anthropic.Anthropic(api_key=config.setting("ANTHROPIC_API_KEY"), timeout=60)
    client.messages.create(model=config.load()["model"]["name"], max_tokens=200, tools=definitions(),
                           output_config={"effort": "low"}, messages=[{"role": "user", "content": "Say OK. Use no tools."}])
