# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 163: The JSON Vault
# MODULE: File Hacker | TOPIC: json module, dumps/loads, File I/O
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your app stores every user's preferences in a JSON settings file.
# When the app starts, it reads the file and applies the settings.
# Users can change options mid-session, and all changes must be saved back.
# JSON is the universal language of configuration — master it here.
#
# 🎯 YOUR MISSION:
# 1) Define a default settings dictionary with nested values
# 2) Use json.dumps(settings, indent=2) to write to settings.json
# 3) Use json.load() / json.loads() to read it back
# 4) Update one nested setting (e.g., change the theme color)
# 5) Pretty-print the full JSON to terminal
# 6) Show json.dumps with sort_keys=True for alphabetically ordered output
#
# 💡 HINT: json.dump() writes to a file; json.dumps() returns a string. Same for load/loads.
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

SETTINGS_FILE = "settings.json"

# ── STEP 1: Default settings dictionary ───────────────────────────────────────
default_settings = {
    "app_name": "CodeVault",
    "version": "2.1.0",
    "theme": {
        "name": "dark",
        "primary_color": "#1E1E2E",
        "accent_color": "#CBA6F7",
        "font_size": 14
    },
    "editor": {
        "tab_size": 4,
        "auto_save": True,
        "word_wrap": False,
        "show_line_numbers": True
    },
    "notifications": {
        "email": True,
        "push": False,
        "frequency": "daily"
    },
    "max_open_files": 10,
    "language": "en-US"
}

# ── STEP 2: json.dumps → write to file ────────────────────────────────────────
json_string = json.dumps(default_settings, indent=2)   # indent=2 = pretty format

with open(SETTINGS_FILE, "w") as f:
    f.write(json_string)

# Alternative: json.dump() writes directly to a file object
# with open(SETTINGS_FILE, "w") as f:
#     json.dump(default_settings, f, indent=2)

print(f"✅ Settings written to {SETTINGS_FILE}")

# ── STEP 3: Read back with json.load() ────────────────────────────────────────
with open(SETTINGS_FILE, "r") as f:
    loaded_settings = json.load(f)              # Parses file → Python dict

# json.loads() parses a STRING (not file):
raw_json_str = '{"debug": true, "level": 5}'
parsed = json.loads(raw_json_str)
print(f"\n🔍 json.loads() example: {parsed}")
print(f"   debug={parsed['debug']}, level={parsed['level']}")

# ── STEP 4: Update a nested setting ───────────────────────────────────────────
print(f"\n🎨 Theme before: {loaded_settings['theme']['name']}")
loaded_settings["theme"]["name"] = "catppuccin-mocha"
loaded_settings["theme"]["accent_color"] = "#89DCEB"
loaded_settings["editor"]["tab_size"] = 2

# Save updated settings back to file
with open(SETTINGS_FILE, "w") as f:
    json.dump(loaded_settings, f, indent=2)

print(f"🎨 Theme after:  {loaded_settings['theme']['name']}")
print("✅ Updated settings saved back to file")

# ── STEP 5: Pretty-print to terminal ──────────────────────────────────────────
print("\n" + "═" * 50)
print("📋  CURRENT SETTINGS (pretty-printed)")
print("═" * 50)
print(json.dumps(loaded_settings, indent=2))

# ── STEP 6: sort_keys=True for alphabetical output ────────────────────────────
print("\n" + "─" * 50)
print("🔡  SORTED KEYS version:")
print("─" * 50)
sorted_json = json.dumps(loaded_settings, indent=2, sort_keys=True)
print(sorted_json)

# Handy: JSON supports only these types → Python equivalents:
# JSON string → str | JSON number → int/float | JSON boolean → bool
# JSON null → None | JSON array → list | JSON object → dict
print("\n📌 JSON only supports: str, int, float, bool, None, list, dict")
print("   datetime objects must be converted to strings before JSON serialization!")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ json.dumps / json.dump — "s" means string, no "s" means file object
# ✅ json.loads / json.load — same pattern for reading JSON
# ✅ indent=2 — makes JSON human-readable instead of one long line
# ✅ sort_keys=True — guarantees consistent alphabetical key ordering
# ✅ Nested dict access — settings["theme"]["color"] drills into nested objects

# 🔗 BUILDS ON: Exercise 162 — Reading and writing files
# 🚀 NEXT: Exercise 164 — The Log Analyzer
