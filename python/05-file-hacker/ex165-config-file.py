# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 165: The Config File
# MODULE: File Hacker | TOPIC: JSON Config, Program Behavior
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building an app where NOTHING is hardcoded.
# Language, theme, max results, debug mode — all live in config.json.
# A developer can change the app's entire personality by editing one file.
# This is how real production software is built. Config-driven design rules.
#
# 🎯 YOUR MISSION:
# 1) Write config.json with: language, theme, max_results, debug_mode, api_timeout
# 2) Load config at startup and greet the user in the configured language
# 3) Use config values to change program behavior (if debug_mode: print extra info)
# 4) Override config at runtime with a "command-line style" dict update
# 5) Save the modified config back to disk
#
# 💡 HINT: dict.update(other_dict) merges two dicts — perfect for config overrides.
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
#
# ────────────────────────────────────────────────────
import json
import datetime

CONFIG_FILE = "config.json"

# ── STEP 1: Write config.json ──────────────────────────────────────────────────
default_config = {
    "language": "en",
    "theme": "dark",
    "max_results": 25,
    "debug_mode": False,
    "api_timeout": 10,
    "app_name": "DataDash",
    "version": "1.4.2",
    "features": {
        "experimental_ui": False,
        "auto_refresh": True,
        "refresh_interval_seconds": 60
    }
}

with open(CONFIG_FILE, "w") as f:
    json.dump(default_config, f, indent=2)

print(f"✅ {CONFIG_FILE} written\n")

# ── STEP 2: Load config at startup ────────────────────────────────────────────
with open(CONFIG_FILE, "r") as f:
    config = json.load(f)

# Greeting based on configured language
greetings = {
    "en": "Welcome to",
    "es": "Bienvenido a",
    "fr": "Bienvenue dans",
    "de": "Willkommen bei",
    "pt": "Bem-vindo ao",
}
greeting = greetings.get(config["language"], "Welcome to")
print(f"🌍 {greeting} {config['app_name']} v{config['version']}")
print(f"   Theme: {config['theme']} | Max results: {config['max_results']}")

# ── STEP 3: Config-driven behavior ────────────────────────────────────────────
def fetch_data(query, config):
    """Simulate a data fetch — behavior changes based on config."""
    print(f"\n🔍 Searching for: '{query}'")

    if config["debug_mode"]:
        print(f"   [DEBUG] Timeout: {config['api_timeout']}s")
        print(f"   [DEBUG] Language filter: {config['language']}")
        print(f"   [DEBUG] Timestamp: {datetime.datetime.now().isoformat()}")

    # Simulate results (in reality this would be an API call)
    results = [f"Result #{i+1} for '{query}'" for i in range(20)]
    limited = results[:config["max_results"]]   # Respect max_results!

    if config["debug_mode"]:
        print(f"   [DEBUG] Returned {len(limited)}/{len(results)} results")

    return limited

results = fetch_data("python tutorials", config)
print(f"   Found {len(results)} results (max_results={config['max_results']})")

# ── STEP 4: Runtime override (command-line style) ─────────────────────────────
# Simulate passing --debug --max-results=5 --language=es flags
cli_overrides = {
    "debug_mode": True,
    "max_results": 5,
    "language": "es"
}

print("\n⚙️  Applying CLI overrides:")
for key, val in cli_overrides.items():
    print(f"   {key}: {config[key]} → {val}")

config.update(cli_overrides)   # Merge overrides into config

# Re-run with new settings
results2 = fetch_data("machine learning", config)
greeting2 = greetings.get(config["language"], "Welcome to")
print(f"\n   Now greeting in '{config['language']}': {greeting2} {config['app_name']}")

# ── STEP 5: Save modified config back ─────────────────────────────────────────
with open(CONFIG_FILE, "w") as f:
    json.dump(config, f, indent=2)

print(f"\n💾 Modified config saved to {CONFIG_FILE}")

# Verify by reading back and showing final state
with open(CONFIG_FILE, "r") as f:
    saved = json.load(f)

print("\n📋 Final config.json:")
print(json.dumps(saved, indent=2))
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ Config-driven design — behavior controlled by data, not code changes
# ✅ dict.update() — merges one dict into another, later values win
# ✅ Conditional behavior — if config["debug_mode"] gates expensive logging
# ✅ Config persistence — load → modify in memory → save back to disk cycle
# ✅ json.load() vs json.loads() — load() reads a file object, loads() reads a string

# 🔗 BUILDS ON: Exercise 163 — JSON Vault (json module)
# 🚀 NEXT: Exercise 166 — The File Encryptor
