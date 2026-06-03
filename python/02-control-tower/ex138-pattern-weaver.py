# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 138: The Pattern Weaver
# MODULE: Control Tower | TOPIC: Nested loops, String Manipulation
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're generating decorative terminal patterns for a retro hacker
# interface. The UI is text-only — no images, no CSS. Every shape must
# be constructed character by character using nested loops and space
# calculations. Five patterns, five shapes, one screen.
#
# 🎯 YOUR MISSION:
# 1) Right triangle of * (5 rows)
# 2) Inverted triangle (5 rows, biggest first)
# 3) Diamond (expand to centre then contract)
# 4) Hollow square (only the border, interior is spaces)
# 5) Checkerboard pattern (8×8, alternating # and space)
#
# 💡 HINT: Diamond = right-align then left-align. Use " " * (n - i) for
#    leading spaces. Hollow square: print "*" only if row or col is on the edge.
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
def section(title):
    print(f"\n  ── {title} {'─' * (36 - len(title))}")

N = 5   # triangle / diamond size
SQ = 6  # hollow square size
CB = 8  # checkerboard size

print("=" * 44)
print("   🕹️   PATTERN WEAVER — Retro Hacker UI")
print("=" * 44)

# 1) Right Triangle
section("Right Triangle")
for i in range(1, N + 1):
    print("  " + "* " * i)

# 2) Inverted Triangle
section("Inverted Triangle")
for i in range(N, 0, -1):
    print("  " + "* " * i)

# 3) Diamond
section("Diamond")
for i in range(1, N + 1):
    spaces = " " * (N - i)
    stars  = "* " * i
    print(f"  {spaces}{stars}")
for i in range(N - 1, 0, -1):
    spaces = " " * (N - i)
    stars  = "* " * i
    print(f"  {spaces}{stars}")

# 4) Hollow Square
section(f"Hollow Square ({SQ}×{SQ})")
for row in range(SQ):
    line = ""
    for col in range(SQ):
        if row == 0 or row == SQ - 1 or col == 0 or col == SQ - 1:
            line += "* "
        else:
            line += "  "
    print(f"  {line}")

# 5) Checkerboard (8×8)
section(f"Checkerboard ({CB}×{CB})")
for row in range(CB):
    line = ""
    for col in range(CB):
        if (row + col) % 2 == 0:
            line += "# "
        else:
            line += "  "
    print(f"  {line}")

print("\n" + "=" * 44)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Nested loops — inner loop runs completely for each outer loop iteration
# ✅ Space calculation — " " * (N - i) creates decreasing/increasing indentation
# ✅ Border detection — row == 0 or row == SQ-1 checks if you're on an edge
# ✅ Checkerboard logic — (row + col) % 2 alternates cells without any if-chain
#
# 🔗 BUILDS ON: Exercise 137 — for loops and helper functions
# 🚀 NEXT: Exercise 139 — The List Walker
