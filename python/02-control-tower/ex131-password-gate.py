# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 131: The Password Gate
# MODULE: Control Tower | TOPIC: while loop, input(), Counter
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the login terminal for a secure government facility.
# Unauthorized access is a federal offense — so the system is strict.
# Users get exactly 3 attempts. Each wrong try reveals the remaining
# count. On the third failure, the terminal locks and alerts the admin.
#
# 🎯 YOUR MISSION:
# 1) Hardcode the correct password
# 2) Use a while loop with an attempt counter
# 3) Correct: print "✅ Access Granted! Welcome."
# 4) Wrong: print "❌ Wrong. X tries remaining."
# 5) After 3 fails: print "🔒 System locked. Contact admin."
# 6) Make the check case-insensitive
#
# 💡 HINT: attempts = 0; while attempts < MAX: attempts += 1
#    .lower() on both sides makes comparison case-insensitive.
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
CORRECT_PASSWORD = "Falcon77"
MAX_ATTEMPTS     = 3

print("=" * 44)
print("   🔐  SECTOR 7 — SECURE ACCESS TERMINAL")
print("=" * 44)

attempts = 0
access_granted = False

while attempts < MAX_ATTEMPTS:
    remaining = MAX_ATTEMPTS - attempts
    guess     = input(f"\n  Enter password [{remaining} attempt(s) left]: ")
    attempts += 1

    if guess.lower() == CORRECT_PASSWORD.lower():
        access_granted = True
        break
    else:
        left = MAX_ATTEMPTS - attempts
        if left > 0:
            print(f"  ❌ Wrong. {left} {'try' if left == 1 else 'tries'} remaining.")
        # If no tries left, the while condition will exit

if access_granted:
    print()
    print("  ✅ Access Granted! Welcome, Agent.")
    print("  ── Initializing secure session... ──")
else:
    print()
    print("  🔒 System locked. Contact admin.")
    print("  ── Alert sent to security@sector7.gov ──")

print("=" * 44)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ while loop — repeats a block as long as a condition is True
# ✅ break — exits a loop immediately when the goal is reached
# ✅ Counter pattern — attempts += 1 tracks how many times something ran
# ✅ Case-insensitive compare — .lower() on both sides ignores case differences
#
# 🔗 BUILDS ON: Exercise 130 — Bootcamp complete; starting Control Flow
# 🚀 NEXT: Exercise 132 — The Grade Machine
