# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 129: The Number Formatter
# MODULE: Python Bootcamp | TOPIC: Number Formatting, f-strings
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your financial reporting tool serves both data scientists and
# executives. Scientists want scientific notation; executives want
# "$1.2M". Developers want raw precision; dashboards want commas.
# One number, many faces — your formatter handles them all.
#
# 🎯 YOUR MISSION:
# 1) Start with n = 1234567.89
# 2) f"{n:,.2f}" — comma-formatted with 2 decimals
# 3) Currency: f"${n:,.2f}"
# 4) Percentage: f"{0.1234:.1%}"
# 5) Scientific notation: f"{n:.2e}"
# 6) Write human_readable(n) that returns "1.2M", "3.4B", etc.
#
# 💡 HINT: f"{n:,.2f}" uses a comma as thousands separator.
#    f"{0.25:.1%}" outputs "25.0%" automatically — Python handles the × 100.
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
n = 1234567.89

def human_readable(value):
    """Convert a number to a human-friendly string like 1.2M or 3.4B."""
    abs_val = abs(value)
    sign    = "-" if value < 0 else ""
    if abs_val >= 1_000_000_000:
        return f"{sign}{abs_val / 1_000_000_000:.1f}B"
    elif abs_val >= 1_000_000:
        return f"{sign}{abs_val / 1_000_000:.1f}M"
    elif abs_val >= 1_000:
        return f"{sign}{abs_val / 1_000:.1f}K"
    else:
        return f"{sign}{abs_val:.2f}"

print("=" * 50)
print("     💰  NUMBER FORMATTER — ALL FORMATS")
print("=" * 50)
print(f"  Raw value          : {n}")
print()
print(f"  Comma-formatted    : {n:,.2f}")
print(f"  Currency (USD)     : ${n:,.2f}")
print(f"  Currency (EUR)     : €{n:,.2f}")
print()
pct = 0.1234
print(f"  Percentage input   : {pct}")
print(f"  Percentage output  : {pct:.1%}")
print(f"  Percentage (exact) : {pct:.4%}")
print()
print(f"  Scientific (2 dp)  : {n:.2e}")
print(f"  Scientific (4 dp)  : {n:.4e}")
print()
print(f"  Human readable     : {human_readable(n)}")

# Test human_readable with more values
test_cases = [999, 4500, 123456, 1_200_000, 5_400_000_000, -2_300_000]
print()
print("  ── human_readable() test cases ────────")
for val in test_cases:
    print(f"  {val:>15,}  →  {human_readable(val)}")
print("=" * 50)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ :, format — adds comma thousands separators in f-strings
# ✅ :% format — multiplies by 100 and appends %, handling percentages
# ✅ :e format — scientific notation with controlled decimal places
# ✅ Custom functions — when built-in formats fall short, write your own
#
# 🔗 BUILDS ON: Exercise 128 — String slicing and indexing
# 🚀 NEXT: Exercise 130 — The Multiline Poet
