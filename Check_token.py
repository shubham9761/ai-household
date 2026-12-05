"""
Inspect a Firebase ID token locally (no signature verification, no network).

EASIEST USAGE (no pasting into the terminal):
  1. Create a file called  token.txt  in the same folder as this script.
  2. Paste the full ID token into token.txt and SAVE it.
  3. Run:   python check_token.py
     (the script reads token.txt automatically)

Other ways:
  python check_token.py mytoken.txt      # read a specific file
  python check_token.py eyJhbGci...       # pass the token directly

It reports:
  - whether the token is truncated (must have exactly 3 dot-separated parts)
  - the project it belongs to (aud / iss)
  - whether that matches this backend's project
  - whether the token is expired
"""

import base64
import json
import os
import sys
import time

# This backend's project (from app/firebase/firebase_key.json -> project_id)
EXPECTED_PROJECT = "household-ai-auth"


def b64url_decode(segment: str) -> bytes:
    padding = "=" * (-len(segment) % 4)          # add missing base64 padding
    return base64.urlsafe_b64decode(segment + padding)


def load_token() -> str:
    # 1) explicit argument: a file path, or the raw token
    if len(sys.argv) > 1:
        arg = sys.argv[1].strip()
        if os.path.isfile(arg):
            print(f"Reading token from file: {arg}")
            with open(arg, "r", encoding="utf-8") as f:
                return f.read().strip()
        return arg

    # 2) default: token.txt next to this script
    here = os.path.dirname(os.path.abspath(__file__))
    default_file = os.path.join(here, "token.txt")
    if os.path.isfile(default_file):
        print("Reading token from file: token.txt")
        with open(default_file, "r", encoding="utf-8") as f:
            return f.read().strip()

    # 3) last resort: prompt
    return input("Paste the ID token: ").strip()


def main() -> None:
    token = load_token()

    # strip whitespace/newlines that a text file or copy may introduce
    token = "".join(token.split())

    # strip an accidental "Bearer " prefix
    if token.lower().startswith("bearer"):
        token = token[6:].strip()

    if not token:
        print("No token found. Put the token in token.txt and re-run.")
        return

    parts = token.split(".")
    print(f"\nToken length   : {len(token)} chars")
    print(f"Segments found : {len(parts)} (a valid JWT has exactly 3)")
    if len(parts) != 3:
        print("RESULT: TRUNCATED / MALFORMED — the token was clipped on copy.")
        print("        Copy the full token again (they are ~800-1200 chars).")
        return

    try:
        payload = json.loads(b64url_decode(parts[1]))
    except Exception as exc:  # noqa: BLE001
        print(f"RESULT: Could not decode payload -> {exc}")
        print("        The middle segment is corrupted; re-copy the token.")
        return

    aud = payload.get("aud")
    iss = payload.get("iss")
    sub = payload.get("sub")
    exp = payload.get("exp")
    iat = payload.get("iat")

    print(f"\naud (project)  : {aud}")
    print(f"iss (issuer)   : {iss}")
    print(f"sub (uid)      : {sub}")

    project_ok = (aud == EXPECTED_PROJECT) and (
        iss == f"https://securetoken.google.com/{EXPECTED_PROJECT}"
    )
    print(f"\nExpected project: {EXPECTED_PROJECT}")
    print("PROJECT MATCH   : " + ("YES" if project_ok else "NO  <-- wrong project"))

    now = int(time.time())
    if exp is None:
        print("EXPIRY          : no exp claim (not a normal ID token)")
    else:
        remaining = exp - now
        readable = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(exp))
        if remaining <= 0:
            print(f"EXPIRY          : EXPIRED at {readable} "
                  f"({abs(remaining)}s ago) <-- get a fresh token")
        else:
            print(f"EXPIRY          : valid until {readable} "
                  f"(~{remaining // 60} min left)")

    if iat:
        print(f"issued at       : {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(iat))}")

    print()
    if project_ok and exp and exp > now:
        print("VERDICT: token looks correct. If /dashboard/summary still 401s,")
        print("         check for a double 'Bearer ' prefix in your client.")
    else:
        print("VERDICT: this token is why you get 401 — fix the item(s) flagged above.")


if __name__ == "__main__":
    main()