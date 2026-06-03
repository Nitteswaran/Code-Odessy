# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 135: The Multiplication Grid
# MODULE: Control Tower | TOPIC: Nested for loops, String Formatting
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# A local school asked you to build a printable study tool for their
# students. The multiplication table must run from 1×1 to 12×12, with
# perfect column alignment, a header row, a numbered left column, and
# a separator between the header and the data rows. Pixel-perfect or
# the teacher sends it back.
#
# 🎯 YOUR MISSION:
# 1) Use nested for loops (outer = rows, inner = columns)
# 2) Print a header row: "  × |  1   2   3 ..."
# 3) Print a numbered left column (the row multiplier)
# 4) Right-align every cell in a 4-character field
# 5) Add a separator line after the header
#
# 💡 HINT: f"{value:>4}" right-aligns value in a 4-character field.
#    Print the header with the same widths as the data columns.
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
SIZE = 12   # Table goes from 1 to SIZE

print("=" * (5 + SIZE * 4))
print("    📐  MULTIPLICATION TABLE  (1 × 1  to  12 × 12)")
print("=" * (5 + SIZE * 4))

# Header row
header = f"  {'×':>2} |"
for col in range(1, SIZE + 1):
    header += f"{col:>4}"
print(header)

# Separator
print("  " + "─" * 3 + "+" + "─" * (SIZE * 4))

# Data rows
for row in range(1, SIZE + 1):
    line = f"  {row:>2} |"
    for col in range(1, SIZE + 1):
        product = row * col
        line += f"{product:>4}"
    print(line)

print("=" * (5 + SIZE * 4))
print("  Tip: Every row AND column is a skip-counting sequence!")
print("=" * (5 + SIZE * 4))

# Bonus: largest product
print(f"\n  Largest product : {SIZE} × {SIZE} = {SIZE * SIZE}")
print(f"  Diagonal (n×n)  : ", end="")
print(", ".join(str(i * i) for i in range(1, SIZE + 1)))
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Nested for loops — outer loop = rows, inner loop = columns; inner resets each outer step
# ✅ Building a string in a loop — start with a prefix, then += each cell value
# ✅ f"{n:>4}" — right-aligns a number in a fixed-width field for table alignment
# ✅ Header/separator pattern — print the column labels first, then a divider line
#
# 🔗 BUILDS ON: Exercise 134 — while loops and random
# 🚀 NEXT: Exercise 136 — The ATM Machine
