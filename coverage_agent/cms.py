"""Small client for the CMS Coverage API, with an on-disk cache.

The cache makes runs repeatable: every eval run reads the same policy text, even if CMS
publishes a revision in between. It lives in data/, which git ignores.
"""

import hashlib
import json
from pathlib import Path

import httpx

from .errors import NeedsLicense, ToolError

BASE_URL = "https://api.coverage.cms.gov/v1/"


class CmsClient:
    def __init__(self, cache_dir: Path, token: str | None = None, http: httpx.Client | None = None):
        self.cache_dir = Path(cache_dir)
        self.token = token
        self.http = http or httpx.Client(timeout=60)

    def get(self, path: str, refresh: bool = False, **params) -> list[dict]:
        """Return every row of an endpoint, following its pages."""
        name = path.strip("/").replace("/", "_")
        key = hashlib.sha256(json.dumps([path, params], sort_keys=True).encode()).hexdigest()[:12]
        cached = self.cache_dir / f"{name}-{key}.json"
        if cached.exists() and not refresh:
            return json.loads(cached.read_text())

        rows, page = [], {}
        while True:
            body = self._fetch(path, {**params, **page})
            rows += body["data"]
            next_token = body.get("meta", {}).get("next_token")
            if not next_token:
                break
            page = {"next_token": next_token}
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps(rows))
        return rows

    def _fetch(self, path: str, params: dict) -> dict:
        # The token goes in a header, never the URL, so it can't end up in a cache name or log.
        headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
        try:
            reply = self.http.get(BASE_URL + path.strip("/") + "/", params=params, headers=headers)
        except httpx.HTTPError as error:
            raise ToolError(f"Could not reach the CMS Coverage API ({type(error).__name__}).") from error
        if reply.status_code == 401:
            raise NeedsLicense("This document needs a CMS license token, which this run does not have.")
        if reply.status_code != 200:
            raise ToolError(f"The CMS Coverage API returned status {reply.status_code} for {path}.")
        return reply.json()
