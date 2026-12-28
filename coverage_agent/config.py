import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def setting(name: str) -> str:
    """Read one setting from the environment, or from .env. Never print or log what this returns."""
    if name in os.environ:
        return os.environ[name]
    env = ROOT / ".env"
    for line in env.read_text().splitlines() if env.exists() else []:
        key, _, value = line.partition("=")
        if key.strip() == name:
            return value.strip().strip("\"'")
    return ""


def license_accepted() -> bool:
    return setting("CMS_LICENSE_ACCEPTED").lower() == "yes"
