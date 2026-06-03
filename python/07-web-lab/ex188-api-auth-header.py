# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 188: The API Auth Header
# MODULE: Web Lab | TOPIC: Headers, Authentication Patterns
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Three doors, one goal: prove who you are. Real-world APIs all lock their
# doors differently — some want a Bearer token in the Authorization header,
# some want your key as a query param, and some use HTTP Basic Auth from
# the 1990s. A complete API developer knows all three locks.
#
# 🎯 YOUR MISSION:
# 1) Build a headers dict: {"Authorization": "Bearer YOUR_TOKEN"}
# 2) requests.get(url, headers=headers) — see the headers echoed back
# 3) API key as query param: requests.get(url, params={"api_key": "KEY"})
# 4) Basic Auth: requests.get(url, auth=("username", "password"))
# 5) requests.Session() — set persistent headers that apply to every request
# 6) Test against httpbin.org/headers, httpbin.org/basic-auth/user/pass
#
# 💡 HINT: httpbin.org echoes back whatever headers and params you send —
#          perfect for testing auth patterns without a real API key.
#          Session.headers.update({}) adds headers that persist for all requests.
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
import json

HTTPBIN = "https://httpbin.org"

def section(title: str):
    print(f"\n{'─' * 55}")
    print(f"  {title}")
    print(f"{'─' * 55}")

def show(label: str, data: dict):
    print(f"\n  [{label}]")
    print(f"  {json.dumps(data, indent=4)[:400]}")

# ─── Pattern 1: Bearer Token ────────────────────────────────────────────────
section("🔑 Pattern 1: Bearer Token (Authorization header)")

TOKEN = "my_super_secret_token_abc123"
headers = {"Authorization": f"Bearer {TOKEN}"}

r = requests.get(f"{HTTPBIN}/headers", headers=headers)
echoed_headers = r.json().get("headers", {})
print(f"\n  Sent  : Authorization: Bearer {TOKEN[:20]}...")
print(f"  Server saw: {echoed_headers.get('Authorization', 'NOT RECEIVED')}")

# ─── Pattern 2: API Key as Query Param ─────────────────────────────────────
section("🗝️  Pattern 2: API Key as Query Parameter")

API_KEY = "dev_key_xyz789"
r = requests.get(f"{HTTPBIN}/get", params={"api_key": API_KEY, "format": "json"})
args = r.json().get("args", {})
print(f"\n  Sent  : ?api_key={API_KEY}")
print(f"  Full URL : {r.url}")
print(f"  Server saw args: {args}")

# ─── Pattern 3: HTTP Basic Auth ────────────────────────────────────────────
section("🔐 Pattern 3: HTTP Basic Auth")

USERNAME = "user"
PASSWORD = "pass"

# Correct credentials — httpbin validates them in the path
r = requests.get(f"{HTTPBIN}/basic-auth/{USERNAME}/{PASSWORD}",
                 auth=(USERNAME, PASSWORD))
print(f"\n  Status : {r.status_code} {'✅ Authenticated' if r.ok else '❌ Denied'}")
print(f"  Body   : {r.json()}")

# Wrong credentials
r_bad = requests.get(f"{HTTPBIN}/basic-auth/{USERNAME}/{PASSWORD}",
                     auth=("user", "wrongpass"))
print(f"\n  Wrong password → Status : {r_bad.status_code} {'✅' if r_bad.ok else '❌ 401 Unauthorized'}")

# ─── Pattern 4: Session with Persistent Headers ─────────────────────────────
section("🔄 Pattern 4: requests.Session() — Persistent Headers")

session = requests.Session()
session.headers.update({
    "Authorization": "Bearer session_token_12345",
    "X-App-Version": "2.1.0",
    "User-Agent":    "MyApp/2.1 Python-requests",
})

print("\n  Session headers set. Making two requests — headers auto-applied:")

r1 = session.get(f"{HTTPBIN}/headers")
r2 = session.get(f"{HTTPBIN}/get", params={"q": "hello"})

h1 = r1.json().get("headers", {})
print(f"\n  Request 1 headers seen by server:")
for k in ["Authorization", "X-App-Version", "User-Agent"]:
    print(f"    {k}: {h1.get(k, 'NOT FOUND')}")

print(f"\n  Request 2 URL: {r2.url}")
print(f"  Request 2 auth still present: {'Authorization' in r2.json().get('headers', {})}")

# ─── Summary ────────────────────────────────────────────────────────────────
print(f"\n{'═' * 55}")
print("📋 AUTH PATTERN CHEAT SHEET")
print(f"{'═' * 55}")
print("  Bearer Token  → headers={'Authorization': 'Bearer TOKEN'}")
print("  API Key param → params={'api_key': 'KEY'}")
print("  Basic Auth    → auth=('username', 'password')")
print("  Persistent    → session.headers.update({'Authorization': '...'})")
print(f"{'═' * 55}")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Bearer token — the most common modern auth pattern (OAuth2, JWTs)
# ✅ Query param API keys — simple but visible in URLs and logs (less secure)
# ✅ HTTP Basic Auth — auth= tuple, requests encodes it as Base64 automatically
# ✅ requests.Session() — DRY principle applied to HTTP: set headers once, reuse everywhere
#
# 🔗 BUILDS ON: Exercise 181 (headers dict), Exercise 186 (Session concept)
# 🚀 NEXT: Exercise 189 — The Rate Limiter
