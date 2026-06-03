# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 126: The Input Collector
# MODULE: Python Bootcamp | TOPIC: input(), Type Conversion, Validation
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the intake form for a gym membership system.
# The terminal app greets new members, collects their details,
# validates every field, and generates a unique membership ID.
# Bad data in means bad data out — so every input must be checked
# before the member is welcomed aboard.
#
# 🎯 YOUR MISSION:
# 1) Use input() to collect: name, age, weight_kg
# 2) Convert age and weight to numbers (int and float)
# 3) Validate: age must be 16–80; weight must be 30–300
# 4) Generate member_id = first 2 letters of name (upper) + age + random 4-digit number
# 5) Print a formatted membership card
#
# 💡 HINT: Use int(input("Age: ")) to collect and convert in one line.
#    import random; random.randint(1000, 9999) gives a 4-digit number.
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
import random

print("=" * 44)
print("     💪  IRON PEAK GYM — MEMBER INTAKE")
print("=" * 44)

# Collect name
name = input("  Full name   : ").strip()
if not name:
    name = "Unknown Member"

# Collect and validate age
while True:
    try:
        age = int(input("  Age         : "))
        if 16 <= age <= 80:
            break
        print("  ⚠️  Age must be between 16 and 80.")
    except ValueError:
        print("  ⚠️  Please enter a whole number.")

# Collect and validate weight
while True:
    try:
        weight_kg = float(input("  Weight (kg) : "))
        if 30 <= weight_kg <= 300:
            break
        print("  ⚠️  Weight must be between 30 and 300 kg.")
    except ValueError:
        print("  ⚠️  Please enter a number (e.g. 72.5).")

# Generate membership ID
initials  = name[:2].upper()
rand_num  = random.randint(1000, 9999)
member_id = f"{initials}{age}{rand_num}"

# Print membership card
print()
print("╔" + "═" * 42 + "╗")
print("║" + "    ★  IRON PEAK GYM — MEMBERSHIP CARD  ★    "[:42] + "║")
print("╠" + "═" * 42 + "╣")
print(f"║  {'Name':<12}: {name:<26}║")
print(f"║  {'Age':<12}: {age:<26}║")
print(f"║  {'Weight':<12}: {weight_kg:<25.1f}║")
print(f"║  {'Member ID':<12}: {member_id:<26}║")
print(f"║  {'Status':<12}: {'ACTIVE':<26}║")
print("╚" + "═" * 42 + "╝")
print("  Welcome to Iron Peak! Train hard. 🏋️")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ input() — pauses execution and waits for the user to type something
# ✅ Type conversion — wrap input() with int() or float() to get numbers
# ✅ Validation loops — while True + break keeps asking until input is valid
# ✅ random.randint(a, b) — generates a random integer between a and b inclusive
#
# 🔗 BUILDS ON: Exercise 125 — F-string formatting
# 🚀 NEXT: Exercise 127 — The ASCII Artist
