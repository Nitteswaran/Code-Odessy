# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 121: The Mission Brief
# MODULE: Python Bootcamp | TOPIC: Variables, print(), f-strings
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're a field agent receiving your first mission briefing. The
# system auto-generates a formatted mission card from your personal
# data. Every agent gets a unique card — but the template is the same.
# You must code the card generator so the briefing center can use it.
#
# 🎯 YOUR MISSION:
# 1) Create variables: agent_name, codename, age, rank, mission_location
# 2) Add mission_date as a hardcoded string (e.g. "2026-06-03")
# 3) Print a formatted mission brief using f-strings
# 4) Surround the card with a border of dashes or equals signs
# 5) Make it look official — label every field clearly
#
# 💡 HINT: f"{variable}" inserts a variable into a string.
#    Use print("=" * 40) to make a separator line.
#    Real engineers look things up — that's not cheating.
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
agent_name       = "Jordan Blake"
codename         = "SHADOW FALCON"
age              = 34
rank             = "Senior Field Agent"
mission_location = "Prague, Czech Republic"
mission_date     = "2026-06-03"

border = "═" * 50

print(border)
print("          ★  CLASSIFIED MISSION BRIEF  ★")
print(border)
print(f"  AGENT NAME  : {agent_name}")
print(f"  CODENAME    : {codename}")
print(f"  AGE         : {age}")
print(f"  RANK        : {rank}")
print("─" * 50)
print(f"  LOCATION    : {mission_location}")
print(f"  DATE        : {mission_date}")
print("─" * 50)
print("  STATUS      : ACTIVE")
print("  CLEARANCE   : LEVEL 5 — EYES ONLY")
print(border)
print("  This message will self-destruct in 5 seconds.")
print(border)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Variables — store data with a name so you can reuse it
# ✅ f-strings — embed variables inside strings using f"...{var}..."
# ✅ print() — output text; call it many times to build multi-line output
# ✅ String multiplication — "═" * 50 repeats a character for borders
#
# 🔗 BUILDS ON: Starting fresh!
# 🚀 NEXT: Exercise 122 — The Unit Converter
