# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 181: The HTTP Inspector
# MODULE: Web Lab | TOPIC: requests library, Response Object
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building a web monitoring tool for your company's ops team.
# Understanding HTTP responses deeply — not just the body, but status
# codes, headers, timing, and content type — is what separates a real
# monitoring tool from a script that just "checks if the site is up."
#
# 🎯 YOUR MISSION:
# 1) pip install requests (comment only — just a reminder)
# 2) requests.get("https://httpbin.org/get") — store as r
# 3) Print: r.status_code, dict(r.headers), r.elapsed.total_seconds(), r.encoding
# 4) r.json() to parse the JSON body and pretty-print it
# 5) requests.get("https://httpbin.org/status/404") — handle 404 with r.ok check
# 6) requests.get("https://httpbin.org/delay/1", timeout=0.5) — handle Timeout exception
#
# 💡 HINT: r.ok is True for status codes < 400. requests.exceptions.Timeout
#          is the exception class to catch for timeout errors.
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
# pip install requests

import requests
import json

print("=" * 50)
print("🔍 HTTP INSPECTOR")
print("=" * 50)

# --- Step 1: Basic GET request ---
print("\n📡 Fetching https://httpbin.org/get ...")
r = requests.get("https://httpbin.org/get")

print(f"\n📊 STATUS CODE : {r.status_code}")
print(f"⏱️  ELAPSED     : {r.elapsed.total_seconds():.3f}s")
print(f"🔤 ENCODING    : {r.encoding}")

print("\n📋 HEADERS:")
for key, value in dict(r.headers).items():
    print(f"   {key}: {value}")

print("\n📦 JSON BODY:")
data = r.json()
print(json.dumps(data, indent=2))

# --- Step 2: Handle 404 ---
print("\n" + "=" * 50)
print("🔍 Testing 404 response...")
r404 = requests.get("https://httpbin.org/status/404")

if r404.ok:
    print(f"✅ Request succeeded: {r404.status_code}")
else:
    print(f"❌ Request failed: HTTP {r404.status_code} — page not found")

# --- Step 3: Handle Timeout ---
print("\n" + "=" * 50)
print("⏳ Testing timeout (1s delay, 0.5s timeout)...")
try:
    r_slow = requests.get("https://httpbin.org/delay/1", timeout=0.5)
    print(f"✅ Got response: {r_slow.status_code}")
except requests.exceptions.Timeout:
    print("⚠️  Request timed out! Server took too long to respond.")
except requests.exceptions.ConnectionError:
    print("⚠️  Connection error — could not reach the server.")

print("\n✅ Inspection complete.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Response object — status_code, headers, elapsed, encoding, ok, json()
# ✅ r.ok — True when status < 400; cleaner than checking r.status_code == 200
# ✅ timeout parameter — prevents your script hanging forever on slow servers
# ✅ requests.exceptions.Timeout — specific exception for timeout errors
#
# 🔗 BUILDS ON: Basic Python, try/except, dictionaries
# 🚀 NEXT: Exercise 182 — The Joke Fetcher
