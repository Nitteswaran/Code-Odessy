# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 143: The Recursive Counter
# MODULE: Function Factory | TOPIC: Recursion, Base Case
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're demonstrating recursion to junior developers at a bootcamp.
# They've heard the word but it sounds like magic. You'll show them
# three classic recursive functions with the call stack printed out
# so they can literally see each level of the recursion in action.
#
# 🎯 YOUR MISSION:
# 1) countdown(n) — recursive countdown, log each level
# 2) factorial(n) — with call-stack logging so you can see it unwind
# 3) power(base, exp) — without using the ** operator
# 4) All three must have clear base cases
# 5) Show (briefly) what happens without a base case (with sys.setrecursionlimit)
#
# 💡 HINT: Every recursive function needs a base case (the stopping condition)
#    and a recursive case (calling itself with a smaller problem).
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
import sys

INDENT = "  │  "

# 1) Recursive Countdown
def countdown(n, depth=0):
    """Countdown from n to 0, printing each level."""
    pad = INDENT * depth
    print(f"{pad}countdown({n}) called")
    if n <= 0:                              # BASE CASE
        print(f"{pad}→ 🚀 Liftoff!")
        return
    print(f"{pad}→ recurse: countdown({n - 1})")
    countdown(n - 1, depth + 1)            # RECURSIVE CASE

# 2) Factorial with call-stack logging
def factorial(n, depth=0):
    """Return n! with call stack visualised."""
    pad = INDENT * depth
    print(f"{pad}factorial({n})")
    if n <= 1:                              # BASE CASE
        print(f"{pad}→ returns 1  ✅ (base case)")
        return 1
    sub = factorial(n - 1, depth + 1)      # RECURSIVE CASE
    result = n * sub
    print(f"{pad}→ {n} × {sub} = {result}")
    return result

# 3) Power without ** operator
def power(base, exp, depth=0):
    """Return base^exp using recursion (no ** allowed)."""
    pad = INDENT * depth
    print(f"{pad}power({base}, {exp})")
    if exp == 0:                            # BASE CASE: anything^0 = 1
        print(f"{pad}→ returns 1  ✅ (base case)")
        return 1
    sub = power(base, exp - 1, depth + 1)  # RECURSIVE CASE
    result = base * sub
    print(f"{pad}→ {base} × {sub} = {result}")
    return result

# ── Demo ──────────────────────────────────────────────
print("=" * 52)
print("   🔁  RECURSIVE COUNTER — Call Stack Demo")
print("=" * 52)

print("\n  ── 1) countdown(4) ─────────────────────────")
countdown(4)

print("\n  ── 2) factorial(5) ─────────────────────────")
result = factorial(5)
print(f"  FINAL: 5! = {result}")

print("\n  ── 3) power(2, 6) ──────────────────────────")
result = power(2, 6)
print(f"  FINAL: 2^6 = {result}")

print("\n  ── ⚠️  Without a base case (limited to 10) ──")
sys.setrecursionlimit(15)   # Keep it safe
def no_base(n):
    return no_base(n + 1)

try:
    no_base(0)
except RecursionError as e:
    print(f"  RecursionError: {e}")
    print("  Python stopped the infinite recursion for you!")

sys.setrecursionlimit(1000)  # restore

print("=" * 52)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Base case — the stopping condition; without it you get infinite recursion
# ✅ Recursive case — the function calling itself with a simpler/smaller input
# ✅ Call stack — each recursive call adds a frame; unwinding returns values back up
# ✅ RecursionError — Python's built-in protection against infinite recursion
#
# 🔗 BUILDS ON: Exercise 142 — functions and return values
# 🚀 NEXT: Exercise 144 — The Lambda Lab
