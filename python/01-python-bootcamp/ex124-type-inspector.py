# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 124: The Type Inspector
# MODULE: Python Bootcamp | TOPIC: Types, type(), int(), float(), str(), bool()
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're writing the validation layer for a data-import system.
# Data arrives from CSV files, APIs, and web forms — all as raw
# strings or mixed types. Before processing, every value must be
# inspected, documented, and safely converted to the right type.
# One bad conversion could crash the entire pipeline.
#
# 🎯 YOUR MISSION:
# 1) Create one variable of each type: int, float, str, bool, None
# 2) Print type(x) for each variable
# 3) Convert: str to int, int to float, float to str, "True" to bool
# 4) Show a failing conversion (int("hello")) caught with try/except
# 5) Log all type conversions with clear before/after labels
#
# 💡 HINT: bool("True") returns True, but bool("False") also returns True!
#    To convert "False" correctly, compare: value == "True"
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
print("=" * 52)
print("       🔍 TYPE INSPECTOR — SYSTEM REPORT")
print("=" * 52)

# Step 1: Create one of each type
a_int   = 42
a_float = 3.14
a_str   = "hello"
a_bool  = True
a_none  = None

print("\n  ── RAW VALUES ──────────────────────────────")
for label, val in [("int", a_int), ("float", a_float),
                   ("str", a_str), ("bool", a_bool), ("None", a_none)]:
    print(f"  {label:<8}: {repr(val):<12}  type → {type(val).__name__}")

# Step 2: Safe conversions
print("\n  ── TYPE CONVERSIONS ────────────────────────")

str_num  = "99"
as_int   = int(str_num)
print(f"  str '{str_num}'   → int    : {as_int}  ({type(as_int).__name__})")

as_float = float(a_int)
print(f"  int {a_int}      → float  : {as_float}  ({type(as_float).__name__})")

as_str   = str(a_float)
print(f"  float {a_float}  → str    : '{as_str}'  ({type(as_str).__name__})")

# Correct way to convert "True"/"False" strings
flag_str   = "True"
flag_bool  = flag_str == "True"
print(f"  str '{flag_str}'  → bool   : {flag_bool}  ({type(flag_bool).__name__})")

flag_str2  = "False"
flag_bool2 = flag_str2 == "True"
print(f"  str '{flag_str2}' → bool   : {flag_bool2}  ({type(flag_bool2).__name__})")

# Step 3: Show a failing conversion
print("\n  ── DANGEROUS CONVERSION ────────────────────")
bad_input = "hello"
try:
    result = int(bad_input)
except ValueError as e:
    print(f"  int('{bad_input}') → 💥 ValueError: {e}")
    print("  Caught safely! Pipeline continues running.")

print("=" * 52)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Python types — int, float, str, bool, NoneType are the core data types
# ✅ type() — reveals the type of any variable at runtime
# ✅ Type casting — int(), float(), str() convert between types safely
# ✅ try/except — catches errors so your program doesn't crash on bad input
#
# 🔗 BUILDS ON: Exercise 123 — String methods
# 🚀 NEXT: Exercise 125 — The F-String Artist
