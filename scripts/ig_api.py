"""Shared helpers for ig_publish.py and ig_insights.py (stdlib only).

Facebook Login route: host graph.facebook.com, Page token from .env.instagram.
The token travels only in the Authorization header, never in a URL, and every
printed error is passed through mask() so no token can reach the terminal.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(REPO, ".env.instagram")
API_VERSION = "v26.0"
GRAPH = f"https://graph.facebook.com/{API_VERSION}"
RUPLOAD = f"https://rupload.facebook.com/ig-api-upload/{API_VERSION}"

_TOKEN_RE = re.compile(r"EA[A-Za-z0-9]{10,}")
_SECRETS = []


def mask(text):
    text = str(text)
    for s in _SECRETS:
        if s:
            text = text.replace(s, "<token>")
    return _TOKEN_RE.sub("<token>", text)


def die(msg, code=1):
    print(mask(msg), file=sys.stderr)
    sys.exit(code)


def load_env():
    if not os.path.exists(ENV_FILE):
        die(f"Missing {ENV_FILE}. Setup: docs/research/instagram-api-setup.md (Progress log).")
    env = {}
    with open(ENV_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("IG_USER_ID", "FB_PAGE_TOKEN"):
        if not env.get(k):
            die(f"{k} is missing in .env.instagram")
    for k in ("FB_PAGE_TOKEN", "FB_USER_TOKEN"):
        if env.get(k):
            _SECRETS.append(env[k])
    return env


class GraphError(Exception):
    def __init__(self, status, body):
        self.status = status
        self.body = body if isinstance(body, dict) else {}
        err = self.body.get("error", {}) if isinstance(self.body, dict) else {}
        self.code = err.get("code")
        self.subcode = err.get("error_subcode")
        self.transient = bool(err.get("is_transient")) or self.code in (1, 2, -1, -2) or status >= 500
        msg = err.get("error_user_msg") or err.get("message") or str(body)
        super().__init__(mask(f"HTTP {status} code={self.code} subcode={self.subcode}: {msg}"))


def request(method, url, token, params=None, data=None, headers=None, timeout=120):
    """One HTTP call. params go in the query string (never the token)."""
    if params:
        url = url + ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    hdrs = {"Authorization": f"OAuth {token}"}
    if headers:
        hdrs.update(headers)
    body = data
    if isinstance(data, dict):
        body = urllib.parse.urlencode(data).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url, data=body, method=method, headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            parsed = json.loads(raw)
        except ValueError:
            parsed = {"error": {"message": raw[:500]}}
        raise GraphError(e.code, parsed) from None
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise GraphError(599, {"error": {"message": f"network: {e}", "is_transient": True}}) from None


def get(path, token, retries=3, **params):
    """GET with retries on transient errors (reads are always safe to retry)."""
    for attempt in range(retries):
        try:
            return request("GET", f"{GRAPH}/{path}", token, params=params or None)
        except GraphError as e:
            if not e.transient or attempt == retries - 1:
                raise
            time.sleep(3 * (attempt + 1))


def post(path, token, data):
    return request("POST", f"{GRAPH}/{path}", token, data=data)


def media_id_from(arg, env):
    """Accept a media id, or an instagram.com/reel|p/<code>/ URL (matched by shortcode)."""
    if arg.isdigit():
        return arg
    m = re.search(r"instagram\.com/(?:[^/]+/)?(?:reel|reels|p|tv)/([A-Za-z0-9_-]+)", arg)
    code = m.group(1) if m else arg.strip("/")
    token = env["FB_PAGE_TOKEN"]
    after = None
    for _ in range(20):
        params = {"fields": "id,shortcode,permalink", "limit": 50}
        if after:
            params["after"] = after
        page = get(f"{env['IG_USER_ID']}/media", token, **params)
        for item in page.get("data", []):
            if item.get("shortcode") == code or f"/{code}/" in item.get("permalink", ""):
                return item["id"]
        after = page.get("paging", {}).get("cursors", {}).get("after")
        if not page.get("paging", {}).get("next"):
            break
    die(f"No media with shortcode {code} on this account.")
