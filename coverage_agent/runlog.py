"""One line of JSON per event, written as it happens, so a crash still leaves a record up to that point."""

import json
import time
from pathlib import Path


class RunLog:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.file, self.started = path.open("w"), time.monotonic()

    def write(self, event: str, **details):
        line = {"event": event, "at": round(time.monotonic() - self.started, 2), **details}
        self.file.write(json.dumps(line, ensure_ascii=False) + "\n")
        self.file.flush()


def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]
