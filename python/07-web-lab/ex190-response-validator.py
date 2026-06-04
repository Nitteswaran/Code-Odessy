# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 190: The Response Validator
# MODULE: Web Lab | TOPIC: Status Codes, Exception Handling, Robustness
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Production code lives in a hostile world: servers go down, DNS fails,
# JSON arrives malformed, and someone always calls your function with a
# URL that doesn't exist. A bulletproof API client never crashes —
# it catches every failure, logs it with a timestamp, and returns something
# useful even when the world is on fire.
#
# 🎯 YOUR MISSION:
# 1) requests.get(url, timeout=5) — always set a timeout
# 2) Catch: requests.exceptions.ConnectionError, Timeout, JSONDecodeError
# 3) validate_response(r): classify status — 2xx success, 4xx client error, 5xx server error
# 4) Auto-retry on 5xx errors (up to 3 times with backoff)
# 5) Log all failures: timestamp, url, error type, message
# 6) Never crash — always return a result dict with "ok", "data", "error" keys
#
# 💡 HINT: Structure every return as {"ok": bool, "data": ..., "error": str|None}.
#          This consistent shape means callers never need to guess if it worked.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
import requests
import time
import json
from datetime import datetime, timezone

# ─── Failure Log ────────────────────────────────────────────────────────────

failure_log: list[dict] = []

def log_failure(url: str, error_type: str, message: str):
    """Append a failure record to the in-memory log."""
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "url":        url,
        "error_type": error_type,
        "message":    message,
    }
    failure_log.append(entry)
    print(f"  📋 LOGGED: [{entry['timestamp'][11:19]}] {error_type} — {message[:60]}")

# ─── Response Validator ─────────────────────────────────────────────────────

def validate_response(r: requests.Response) -> dict:
    """
    Classify an HTTP response and return a standardised result dict.
    Shape: {"ok": bool, "status": int, "category": str, "data": any, "error": str|None}
    """
    code = r.status_code

    if 200 <= code < 300:
        category = "success"
        try:
            data = r.json()
        except requests.exceptions.JSONDecodeError:
            data = r.text
        return {"ok": True, "status": code, "category": category, "data": data, "error": None}

    elif 400 <= code < 500:
        category = "client_error"
        messages = {
            400: "Bad request — check your parameters",
            401: "Unauthorized — check your credentials",
            403: "Forbidden — you don't have access",
            404: "Not found — resource doesn't exist",
            429: "Too Many Requests — slow down",
        }
        msg = messages.get(code, f"Client error {code}")
        return {"ok": False, "status": code, "category": category, "data": None, "error": msg}

    elif 500 <= code < 600:
        category = "server_error"
        msg = f"Server error {code} — the server failed"
        return {"ok": False, "status": code, "category": category, "data": None, "error": msg}

    else:
        return {"ok": False, "status": code, "category": "unknown",
                "data": None, "error": f"Unexpected status code {code}"}

# ─── Bulletproof Fetcher ────────────────────────────────────────────────────

def safe_fetch(url: str, timeout: float = 5.0, max_retries: int = 3) -> dict:
    """
    Fetch a URL safely. Never raises. Always returns a result dict.
    Retries up to max_retries times on 5xx server errors.
    """
    delay = 1.0

    for attempt in range(1, max_retries + 1):
        try:
            r = requests.get(url, timeout=timeout)
            result = validate_response(r)

            # Retry on server errors
            if result["category"] == "server_error" and attempt < max_retries:
                log_failure(url, f"HTTP_{r.status_code}",
                            f"{result['error']} (retry {attempt}/{max_retries})")
                time.sleep(delay)
                delay *= 2
                continue

            return result

        except requests.exceptions.ConnectionError as e:
            msg = f"Cannot connect to server: {str(e)[:80]}"
            log_failure(url, "ConnectionError", msg)
            return {"ok": False, "status": None, "category": "connection_error",
                    "data": None, "error": msg}

        except requests.exceptions.Timeout:
            msg = f"Request timed out after {timeout}s"
            log_failure(url, "Timeout", msg)
            if attempt < max_retries:
                print(f"  ↺ Retrying in {delay:.1f}s... (attempt {attempt}/{max_retries})")
                time.sleep(delay)
                delay *= 2
                continue
            return {"ok": False, "status": None, "category": "timeout",
                    "data": None, "error": msg}

        except requests.exceptions.JSONDecodeError as e:
            msg = f"Response body is not valid JSON: {str(e)[:80]}"
            log_failure(url, "JSONDecodeError", msg)
            return {"ok": False, "status": None, "category": "parse_error",
                    "data": None, "error": msg}

        except Exception as e:
            # Catch-all — we promised never to crash
            msg = f"Unexpected error: {type(e).__name__}: {str(e)[:80]}"
            log_failure(url, type(e).__name__, msg)
            return {"ok": False, "status": None, "category": "unknown_error",
                    "data": None, "error": msg}

    # Max retries exhausted on server errors
    log_failure(url, "MaxRetriesExhausted", f"Gave up after {max_retries} attempts")
    return {"ok": False, "status": None, "category": "max_retries",
            "data": None, "error": f"All {max_retries} retry attempts failed"}


def print_result(label: str, result: dict):
    status_symbol = "✅" if result["ok"] else "❌"
    print(f"\n  {status_symbol} {label}")
    print(f"     ok       : {result['ok']}")
    print(f"     status   : {result['status']}")
    print(f"     category : {result['category']}")
    if result["ok"] and result["data"]:
        preview = str(result["data"])[:80]
        print(f"     data     : {preview}...")
    if result["error"]:
        print(f"     error    : {result['error']}")


# ─── Test Suite ─────────────────────────────────────────────────────────────

print("🛡️  RESPONSE VALIDATOR — Bulletproof API Client")
print("=" * 55)

tests = [
    ("Happy path — 200 OK",          "https://httpbin.org/get"),
    ("Client error — 404",           "https://httpbin.org/status/404"),
    ("Client error — 401",           "https://httpbin.org/status/401"),
    ("Server error — 500 (retried)", "https://httpbin.org/status/500"),
    ("Timeout (0.001s)",             "https://httpbin.org/delay/2"),
    ("Bad domain (no DNS)",          "https://this-domain-absolutely-does-not-exist-xyz.com/api"),
]

for label, url in tests:
    print(f"\n📡 {label}")
    result = safe_fetch(url, timeout=0.001 if "Timeout" in label else 5.0, max_retries=2)
    print_result(label, result)

# ─── Failure Log Dump ───────────────────────────────────────────────────────
print(f"\n\n{'═' * 55}")
print(f"📋 FAILURE LOG ({len(failure_log)} entries)")
print(f"{'═' * 55}")
if failure_log:
    for entry in failure_log:
        ts = entry["timestamp"][11:19]
        print(f"  [{ts}] {entry['error_type']:<22} {entry['message'][:45]}")
else:
    print("  No failures logged.")

print("\n✅ All tests complete. Zero crashes.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Structured result dicts — {"ok", "data", "error"} as a consistent contract
# ✅ Status code classification — 2xx/4xx/5xx mean very different things
# ✅ Retry on 5xx only — retrying a 404 is pointless; the resource won't appear
# ✅ Catch-all except — the last-resort guarantee that your code never crashes callers
#
# 🔗 BUILDS ON: All of Module 07 — exercises 181–189
# 🚀 NEXT: Exercise 191 — The Python Butler (Module 08: AI Lab!)
