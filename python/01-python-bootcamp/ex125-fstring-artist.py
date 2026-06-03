# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 125: The F-String Artist
# MODULE: Python Bootcamp | TOPIC: F-strings, Number Formatting
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the receipt generator for a restaurant POS system.
# Every cent must be accounted for, every column must line up, and
# the customer should be able to glance at the receipt and understand
# it instantly. Sloppy formatting loses customer trust — and tips.
#
# 🎯 YOUR MISSION:
# 1) Define 3 menu items with names and prices
# 2) Use f-strings with alignment: f"{'Item':<20}{'Price':>8}"
# 3) Add separator lines between sections
# 4) Calculate tax (8.5%) and add to subtotal
# 5) Print the full formatted receipt with subtotal, tax, and total
#
# 💡 HINT: f"{'text':<20}" left-aligns in 20 chars; f"{9.99:>8.2f}" right-aligns
#    a float with 2 decimal places in an 8-char field.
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
item1, price1 = "Grilled Salmon",    24.99
item2, price2 = "Caesar Salad",      11.50
item3, price3 = "Sparkling Water",    4.75

TAX_RATE = 0.085

subtotal = price1 + price2 + price3
tax      = subtotal * TAX_RATE
total    = subtotal + tax

W = 36  # receipt width

print("─" * W)
print(f"{'★  HARBOUR VIEW BISTRO  ★':^{W}}")
print(f"{'Table 7  |  Server: Maya':^{W}}")
print("─" * W)
print(f"{'ITEM':<20}{'QTY':>4}{'PRICE':>10}")
print("─" * W)
print(f"{item1:<20}{'1':>4}{price1:>10.2f}")
print(f"{item2:<20}{'1':>4}{price2:>10.2f}")
print(f"{item3:<20}{'1':>4}{price3:>10.2f}")
print("─" * W)
print(f"{'Subtotal':<24}{subtotal:>10.2f}")
print(f"{'Tax (8.5%)':<24}{tax:>10.2f}")
print("═" * W)
print(f"{'TOTAL':<24}{total:>10.2f}")
print("═" * W)
print(f"{'Thank you for dining with us!':^{W}}")
print("─" * W)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ f-string alignment — :<N left-aligns, :>N right-aligns in N chars
# ✅ Float formatting — :.2f forces exactly 2 decimal places
# ✅ Center alignment — :^N centers text in N characters
# ✅ Computed values in f-strings — any expression works inside {}
#
# 🔗 BUILDS ON: Exercise 124 — Types and arithmetic
# 🚀 NEXT: Exercise 126 — The Input Collector
