# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 182: The Joke Fetcher
# MODULE: Web Lab | TOPIC: requests, JSON, File I/O
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Remember fetching jokes in JavaScript? Now you're doing it in Python —
# cleaner syntax, same free API, but this time you're saving the jokes
# to a JSON file so your team can laugh offline during the next internet
# outage. Also: Python's requests + json combo is silky smooth.
#
# 🎯 YOUR MISSION:
# 1) requests.get("https://official-joke-api.appspot.com/random_joke")
# 2) Parse JSON: extract setup + punchline, print formatted
# 3) Loop to fetch 5 jokes total
# 4) Save all 5 to jokes.json using json.dump
# 5) Read jokes.json back and print all jokes
# 6) try/except for network failure with a friendly message
#
# 💡 HINT: json.dump(data, file, indent=2) writes pretty JSON.
#          json.load(file) reads it back as a Python object.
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

JOKE_API = "https://official-joke-api.appspot.com/random_joke"
JOKES_FILE = "jokes.json"

def fetch_joke():
    """Fetch a single joke from the API. Returns dict or None."""
    try:
        r = requests.get(JOKE_API, timeout=5)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        print("❌ Network error — are you connected to the internet?")
        return None
    except requests.exceptions.Timeout:
        print("❌ Request timed out — the joke API is taking too long.")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error: {e}")
        return None

def print_joke(joke, number=None):
    """Print a joke nicely formatted."""
    prefix = f"Joke #{number}" if number else "Joke"
    print(f"\n😂 {prefix}")
    print(f"   Q: {joke['setup']}")
    print(f"   A: {joke['punchline']}")

# --- Step 1: Fetch and display a single joke ---
print("=" * 50)
print("🎭 THE JOKE FETCHER")
print("=" * 50)

print("\n📡 Fetching one joke...")
single = fetch_joke()
if single:
    print_joke(single)

# --- Step 2: Batch fetch 5 jokes ---
print("\n\n📡 Fetching 5 jokes for offline reading...")
jokes = []
for i in range(5):
    joke = fetch_joke()
    if joke:
        jokes.append(joke)
        print(f"   ✅ Got joke {i + 1}/5: {joke['setup'][:40]}...")
    else:
        print(f"   ⚠️  Could not fetch joke {i + 1}, skipping.")

# --- Step 3: Save to file ---
if jokes:
    with open(JOKES_FILE, "w") as f:
        json.dump(jokes, f, indent=2)
    print(f"\n💾 Saved {len(jokes)} jokes to {JOKES_FILE}")

# --- Step 4: Read back from file ---
print("\n\n📖 Reading jokes from file...")
try:
    with open(JOKES_FILE, "r") as f:
        saved_jokes = json.load(f)
    print(f"Found {len(saved_jokes)} jokes:\n")
    for i, joke in enumerate(saved_jokes, 1):
        print_joke(joke, number=i)
except FileNotFoundError:
    print("❌ jokes.json not found — fetch step may have failed.")
except json.JSONDecodeError:
    print("❌ jokes.json is corrupted and couldn't be parsed.")

print("\n\n✅ Done! Jokes saved for your offline comedy needs.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ r.raise_for_status() — raises an exception for 4xx/5xx codes automatically
# ✅ json.dump / json.load — writing and reading JSON files in Python
# ✅ try/except for network errors — ConnectionError, Timeout, HTTPError
# ✅ Wrapping API calls in functions — cleaner, reusable, testable code
#
# 🔗 BUILDS ON: Exercise 181 (requests basics), File I/O (Module 05)
# 🚀 NEXT: Exercise 183 — The Weather Oracle
