# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 149: The Pure Functions
# MODULE: Function Factory | TOPIC: Pure vs Impure Functions, Side Effects
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Functional programming's gold medal goes to "pure" functions:
# same input always gives the same output, with zero side effects.
# Today you'll witness exactly why impure functions create mysterious
# bugs — then rewrite them so they behave predictably every time.
#
# 🎯 YOUR MISSION:
# 1) Impure: function using global variable — show the bug (call twice, different result)
# 2) Impure: function that modifies its list argument — show original is changed
# 3) Fix both as pure functions
# 4) Write 3 pure text-processing utilities: clean_text, extract_words, count_chars
# 5) Show that pure functions are easy to test (simple assertions)
#
# 💡 HINT: Pure functions never read globals or mutate arguments. Return new data instead.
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
# ────────────────────────────────────────────────────
import string

# ── 1: IMPURE — depends on global state ──────────────
discount_rate = 0.10   # global mutable state

def apply_discount_impure(price):
    """BUG: result changes whenever discount_rate changes."""
    return price * (1 - discount_rate)

print("=== Impure Global Bug ===")
print(f"apply_discount_impure(100) = {apply_discount_impure(100)}")  # 90.0
discount_rate = 0.50   # someone else changes the global
print(f"apply_discount_impure(100) = {apply_discount_impure(100)}")  # 50.0 — DIFFERENT!

# ── PURE fix ─────────────────────────────────────────
def apply_discount(price, rate):
    """Pure: same inputs → same output, no globals touched."""
    return price * (1 - rate)

print("\n=== Pure Fix ===")
print(f"apply_discount(100, 0.10) = {apply_discount(100, 0.10)}")  # always 90.0
print(f"apply_discount(100, 0.10) = {apply_discount(100, 0.10)}")  # still 90.0


# ── 2: IMPURE — mutates the argument ─────────────────
def add_tax_impure(prices):
    """BUG: modifies the caller's list in-place."""
    for i in range(len(prices)):
        prices[i] *= 1.08
    return prices

print("\n=== Impure Mutation Bug ===")
my_prices = [10.00, 20.00, 30.00]
result = add_tax_impure(my_prices)
print(f"result     = {result}")      # [10.8, 21.6, 32.4]
print(f"my_prices  = {my_prices}")   # [10.8, 21.6, 32.4] — ORIGINAL DESTROYED!

# ── PURE fix ─────────────────────────────────────────
def add_tax(prices, rate=0.08):
    """Pure: returns a NEW list, original untouched."""
    return [p * (1 + rate) for p in prices]

print("\n=== Pure Fix ===")
original = [10.00, 20.00, 30.00]
taxed = add_tax(original)
print(f"taxed    = {taxed}")     # [10.8, 21.6, 32.4]
print(f"original = {original}")  # [10.0, 20.0, 30.0] — SAFE


# ── 3: Pure text-processing utilities ────────────────
def clean_text(text):
    """Remove leading/trailing whitespace and collapse internal spaces."""
    return " ".join(text.split())

def extract_words(text):
    """Return a sorted list of lowercase unique words, punctuation stripped."""
    translator = str.maketrans("", "", string.punctuation)
    cleaned = text.lower().translate(translator)
    return sorted(set(cleaned.split()))

def count_chars(text, include_spaces=False):
    """Count characters in text, optionally excluding spaces."""
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))

# ── 4: Easy to test — no setup needed ────────────────
print("\n=== Pure Function Tests ===")

assert clean_text("  Hello   World  ") == "Hello World"
assert clean_text("no  extra  spaces") == "no extra spaces"
print("clean_text      ✓")

assert extract_words("Hello, world! Hello.") == ["hello", "world"]
assert extract_words("A a A") == ["a"]
print("extract_words   ✓")

assert count_chars("Hello World") == 10
assert count_chars("Hello World", include_spaces=True) == 11
print("count_chars     ✓")

# Show the utilities in action
sample = "  The quick brown fox.  The fox is quick!  "
print(f"\nclean_text     → '{clean_text(sample)}'")
print(f"extract_words  → {extract_words(sample)}")
print(f"count_chars    → {count_chars(clean_text(sample))}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ pure function — same input always produces same output, no side effects
# ✅ global state — reading mutable globals makes functions unpredictable
# ✅ mutation bug — modifying a list argument silently corrupts the caller's data
# ✅ testability — pure functions need zero setup; assertions are trivial to write
#
# 🔗 BUILDS ON: Exercise 148 — Closures (hidden state; now we deliberately avoid it)
# 🚀 NEXT: Exercise 150 — Higher-Order Chef
