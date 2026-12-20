#!/usr/bin/env python3
"""Check one authorized Composio Reddit connection; never read or write Reddit content."""
import json
import os
import re
import sys
import urllib.error
import urllib.request

BASE = "https://backend.composio.dev/api/v3.1/connected_accounts/"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def check(env, open_request=None):
    if env.get("BT38_REDDIT_USE_AUTHORIZED") != "1":
        return "blocked: written authorization for BT38's Reddit use has not been recorded"
    account_id, key = (env.get(x, "").strip() for x in ("BT38_REDDIT_CONNECTION_ID", "COMPOSIO_API_KEY"))
    if not re.fullmatch(r"ca_[A-Za-z0-9_-]{4,100}", account_id) or not key or any(c in key for c in "\r\n"):
        return "blocked: configured connection ID and secret are required"
    request = urllib.request.Request(BASE + account_id, headers={"x-api-key": key, "Accept": "application/json"}, method="GET")
    opener = open_request or urllib.request.build_opener(NoRedirect()).open
    try:
        with opener(request, timeout=10) as response:
            raw = response.read(262145)
        if len(raw) > 262144:
            return "failed: oversized connector response"
        data = json.loads(raw)
    except urllib.error.HTTPError as error:
        return f"failed: connector returned HTTP {error.code}"
    except (OSError, ValueError):
        return "failed: connector could not be reached or returned invalid data"
    if not isinstance(data, dict) or data.get("id") != account_id:
        return "failed: connector did not return the requested account"
    toolkit = data.get("toolkit")
    if not isinstance(toolkit, dict) or str(toolkit.get("slug", "")).lower() != "reddit":
        return "failed: configured connection is not Reddit"
    if data.get("status") != "ACTIVE":
        return "blocked: Reddit connection is not active"
    return "active: managed Reddit connection verified; no Reddit content read and no writes"

if __name__ == "__main__":
    result = check(os.environ)
    print(result)
    sys.exit(0 if result.startswith("active:") else 1)
