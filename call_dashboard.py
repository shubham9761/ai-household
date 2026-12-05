"""
Call /dashboard/summary directly, using the exact token bytes from token.txt.
This removes Swagger / manual paste from the loop, so if the token in the file
is valid, this WILL succeed. No extra packages required (uses urllib).

Usage:
    python call_dashboard.py
    python call_dashboard.py http://127.0.0.1:8000/dashboard/analytics-cards
"""

import json
import os
import sys
import urllib.error
import urllib.request

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/dashboard/summary"

here = os.path.dirname(os.path.abspath(__file__))
token_path = os.path.join(here, "token.txt")

with open(token_path, "r", encoding="utf-8") as f:
    raw = f.read()

# Remove ALL whitespace/newlines that copy or the file may have introduced.
token = "".join(raw.split())
if token.lower().startswith("bearer"):
    token = token[6:].strip()

print(f"Token length being sent: {len(token)} chars")
print(f"Last 6 chars: ...{token[-6:]}")
print(f"Calling: {URL}\n")

req = urllib.request.Request(URL)
req.add_header("Authorization", f"Bearer {token}")
req.add_header("Accept", "application/json")

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        body = resp.read().decode("utf-8")
        print(f"HTTP {resp.status}")
        try:
            print(json.dumps(json.loads(body), indent=2)[:2000])
        except Exception:
            print(body[:2000])
except urllib.error.HTTPError as e:
    body = e.read().decode("utf-8")
    print(f"HTTP {e.code}")
    print(body)
except urllib.error.URLError as e:
    print(f"Could not reach server: {e}. Is uvicorn running on port 8000?")