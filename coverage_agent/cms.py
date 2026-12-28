"""Small client for the CMS Coverage API, with an on-disk cache.

The cache makes runs repeatable: every eval run reads the same policy text, even if CMS
publishes a revision in between. It lives in data/, which git ignores.
"""

import hashlib
import json
import re
from pathlib import Path
from threading import Lock

import httpx

from .errors import NeedsLicense, ToolError

BASE_URL = "https://api.coverage.cms.gov/v1/"
LICENSE_ENDPOINT = "metadata/license-agreement"

# Local policy data comes bundled with code sets owned by others: CPT (AMA), CDT (ADA) and
# UB-04 (AHA). We keep only HCPCS Level II, which CMS itself maintains: a letter and four
# digits. D codes have that shape too, but they are CDT. Filtering happens before anything
# is cached, so the other sets are never stored.
KEPT_CODE = re.compile(r"[A-CE-V]\d{4}")
UB04_ENDPOINTS = ("bill-codes", "revenue-code")
UB04_FIELDS = ("revenue_para",)


def drop_licensed_codes(rows: list[dict]) -> list[dict]:
    kept = [r for r in rows if "hcpc_code_id" not in r or KEPT_CODE.fullmatch(str(r["hcpc_code_id"]).strip())]
    return [{k: v for k, v in r.items() if k not in UB04_FIELDS} for r in kept]


class CmsClient:
    """license_accepted must reflect a decision by the person running this. CMS treats asking for
    a token as agreeing to the AMA, ADA and AHA terms, so without it no token is requested."""

    def __init__(self, cache_dir: Path, license_accepted: bool = False, http: httpx.Client | None = None):
        self.cache_dir = Path(cache_dir)
        self.license_accepted = license_accepted
        self.http = http or httpx.Client(timeout=60)
        self._token: str | None = None  # lasts an hour; kept in memory only
        self._lock = Lock()

    def get(self, path: str, refresh: bool = False, **params) -> list[dict]:
        """Return every row of an endpoint, following its pages."""
        if path.strip("/").endswith(UB04_ENDPOINTS):
            raise ToolError("This project does not use UB-04 billing data.")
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
        rows = drop_licensed_codes(rows)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps(rows))
        return rows

    def _fetch(self, path: str, params: dict) -> dict:
        used = self._token
        reply = self._request(path, params, used)
        if reply.status_code == 401 and self.license_accepted:
            # No token yet, or it expired mid-run.
            reply = self._request(path, params, self._new_token(used))
        if reply.status_code == 401:
            raise NeedsLicense("This document needs a CMS license token. The person running this must accept the "
                               "license terms first; see .env.example.")
        if reply.status_code != 200:
            raise ToolError(f"The CMS Coverage API returned status {reply.status_code} for {path}.")
        return reply.json()

    def _request(self, path: str, params: dict, token: str | None) -> httpx.Response:
        # The token goes in a header, never the URL, so it can't end up in a cache name or log.
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        try:
            return self.http.get(BASE_URL + path.strip("/") + "/", params=params, headers=headers)
        except httpx.HTTPError as error:
            raise ToolError(f"Could not reach the CMS Coverage API ({type(error).__name__}).") from error

    def _new_token(self, rejected: str | None) -> str | None:
        with self._lock:  # parallel requests share one new token
            if self._token == rejected:
                reply = self._request(LICENSE_ENDPOINT, {}, None)
                self._token = reply.json()["data"][0]["Token"] if reply.status_code == 200 else None
            return self._token
