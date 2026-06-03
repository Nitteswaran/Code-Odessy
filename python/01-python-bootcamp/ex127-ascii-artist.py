# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 127: The ASCII Artist
# MODULE: Python Bootcamp | TOPIC: print(), String Multiplication, Loops
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the title screen for a terminal-based space game.
# No graphics engine — just characters on a screen. The logo, the
# rocket, the borders — all crafted from ASCII art. The players
# see this every time they launch the game, so it has to look great.
#
# 🎯 YOUR MISSION:
# 1) Print a rocket ship using ASCII art (at least 10 lines)
# 2) Print a border frame around a title text
# 3) Use string multiplication: "=" * 40 for separator lines
# 4) Print a wave pattern using a for loop and spaces
#
# 💡 HINT: " " * n prints n spaces — use this to indent shapes.
#    Use a for loop with range(n) and vary the indentation each step.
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
import math

# ── Rocket Ship (ASCII art) ─────────────────────────
print("=" * 40)
print("         LAUNCHING ROCKET...")
print("=" * 40)
rocket = [
    "           /\\          ",
    "          /  \\         ",
    "         / ** \\        ",
    "        /______\\       ",
    "       |  ====  |      ",
    "       |  ====  |      ",
    "       |________|      ",
    "      /|        |\\     ",
    "     / |________|  \\   ",
    "    /_______________\\  ",
    "          |  |         ",
    "         *|  |*        ",
    "        **|  |**       ",
]
for line in rocket:
    print(line)
print()

# ── Title Card with Border ───────────────────────────
title = "STAR VOYAGER  v1.0"
pad   = 4
inner = len(title) + pad * 2
print("+" + "─" * inner + "+")
print("|" + " " * inner + "|")
print("|" + " " * pad + title + " " * pad + "|")
print("|" + " " * inner + "|")
print("+" + "─" * inner + "+")
print()

# ── Wave Pattern using a for loop ────────────────────
print("  SIGNAL WAVE:")
amplitude = 6
for i in range(40):
    offset = int(amplitude + amplitude * math.sin(i * 0.4))
    print(" " * offset + "~")
print()
print("=" * 40)
print("      Press ENTER to begin your journey...")
print("=" * 40)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ String multiplication — "x" * n repeats character n times for shapes
# ✅ Multi-line strings in a list — store ASCII art rows, loop to print
# ✅ math.sin() — produces a smooth wave when combined with a loop index
# ✅ Dynamic indentation — " " * offset shifts output horizontally
#
# 🔗 BUILDS ON: Exercise 126 — print() and string tricks
# 🚀 NEXT: Exercise 128 — The Word Sculptor
