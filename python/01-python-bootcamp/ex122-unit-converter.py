# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 122: The Unit Converter
# MODULE: Python Bootcamp | TOPIC: Variables, Arithmetic, Floats
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your startup just went international. Users in the US expect miles
# and pounds; users in Europe expect kilometres and kilograms. Your
# app needs a conversion module that takes metric values and outputs
# both systems side by side — clean, rounded, and professional.
#
# 🎯 YOUR MISSION:
# 1) Create variables: km = 5.0, kg = 70.0, celsius = 37.0
# 2) Calculate: miles (km * 0.621371), lbs (kg * 2.20462),
#    fahrenheit ((celsius * 9/5) + 32)
# 3) Print a conversion table with original and converted values
# 4) Round all results to 2 decimal places using round()
#
# 💡 HINT: round(value, 2) rounds to 2 decimal places.
#    Use f-strings with alignment: f"{'Label':<20}{value:>10}"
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
km      = 5.0
kg      = 70.0
celsius = 37.0

miles      = round(km * 0.621371, 2)
lbs        = round(kg * 2.20462, 2)
fahrenheit = round((celsius * 9 / 5) + 32, 2)

header = "─" * 48
print("=" * 48)
print("          🌍  UNIT CONVERSION TABLE  🌍")
print("=" * 48)
print(f"  {'Measurement':<18} {'Metric':>10} {'Imperial':>12}")
print(header)
print(f"  {'Distance':<18} {km:>8} km   {miles:>8} mi")
print(f"  {'Weight':<18} {kg:>8} kg   {lbs:>8} lbs")
print(f"  {'Temperature':<18} {celsius:>8} °C   {fahrenheit:>8} °F")
print("=" * 48)
print(f"  Formulas used:")
print(f"    km  → miles : × 0.621371")
print(f"    kg  → lbs   : × 2.20462")
print(f"    °C  → °F    : (°C × 9/5) + 32")
print("=" * 48)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Floats — numbers with decimals, used for real-world measurements
# ✅ Arithmetic operators — *, /, + work on numbers just like a calculator
# ✅ round(n, digits) — controls decimal precision in your output
# ✅ f-string alignment — f"{'text':<20}" pads left; f"{val:>10}" pads right
#
# 🔗 BUILDS ON: Exercise 121 — Variables and print()
# 🚀 NEXT: Exercise 123 — The String Dissector
