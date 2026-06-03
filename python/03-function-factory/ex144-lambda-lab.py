# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 144: The Lambda Lab
# MODULE: Function Factory | TOPIC: lambda, sorted(), map(), filter()
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're the data wrangling specialist on a fast-moving analytics team.
# There's no time to write ten-line functions for simple transformations.
# Using lambda with map(), filter(), and sorted(), you'll reshape
# entire datasets in single expressions that read like English.
#
# 🎯 YOUR MISSION:
# 1) Sort a list of tuples by their 2nd element
# 2) Sort a list of dicts by a nested key
# 3) map(lambda): double all numbers in a list
# 4) filter(lambda): keep only even numbers
# 5) Chain: filter evens → double them → sort descending — all in one expression
#
# 💡 HINT: sorted(items, key=lambda x: x[1]) — the key= picks what to sort by.
#    list(map(lambda x: x*2, nums)) — map() returns a lazy iterator; wrap in list().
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
print("   λ  LAMBDA LAB — Functional One-Liners")
print("=" * 52)

# 1) Sort list of tuples by 2nd element (score)
players = [("Alice", 88), ("Bob", 95), ("Charlie", 72), ("Diana", 95), ("Eve", 61)]
by_score = sorted(players, key=lambda x: x[1], reverse=True)
print("\n  ── Sort tuples by 2nd element (score desc) ──")
for rank, (name, score) in enumerate(by_score, 1):
    print(f"    {rank}. {name:<10} {score}")

# 2) Sort list of dicts by nested key
products = [
    {"name": "Widget",  "price": 9.99,  "stock": 120},
    {"name": "Gadget",  "price": 24.99, "stock": 45},
    {"name": "Doohickey","price": 4.49, "stock": 300},
    {"name": "Thingamajig","price": 14.99,"stock": 80},
]
by_price = sorted(products, key=lambda p: p["price"])
print("\n  ── Sort dicts by price (ascending) ──────────")
for p in by_price:
    print(f"    {p['name']:<15} ${p['price']:.2f}  (stock: {p['stock']})")

# 3) map(): double all numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
doubled = list(map(lambda x: x * 2, numbers))
print(f"\n  ── map(lambda x: x*2, {numbers}) ──")
print(f"    → {doubled}")

# 4) filter(): keep only even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"\n  ── filter(lambda x: x%2==0, {numbers}) ──")
print(f"    → {evens}")

# 5) Chain: filter evens → double → sort descending
big_list = list(range(1, 21))
result   = sorted(
    map(lambda x: x * 2,
        filter(lambda x: x % 2 == 0, big_list)),
    reverse=True
)
print(f"\n  ── Chain: evens → ×2 → sorted desc (from 1-20) ──")
print(f"    → {result}")

# Bonus: lambda as a variable
square = lambda x: x ** 2
cube   = lambda x: x ** 3
ops    = [("square", square), ("cube", cube)]
print("\n  ── Lambda as a variable ───────────────────")
for label, fn in ops:
    print(f"    {label}(5) = {fn(5)}")

print("=" * 52)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ lambda — an anonymous one-expression function: lambda args: expression
# ✅ sorted(key=) — sorts by any attribute by providing a key function
# ✅ map() — applies a function to every element of an iterable (lazy)
# ✅ filter() — keeps elements where the function returns True (lazy)
#
# 🔗 BUILDS ON: Exercise 143 — functions and return values
# 🚀 NEXT: Exercise 145 — The Decorator Doorman
