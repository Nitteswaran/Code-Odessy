# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 150: The Higher Order Chef
# MODULE: Function Factory | TOPIC: Higher-Order Functions, compose, functools.partial
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# In functional programming, functions are first-class citizens —
# you pass them around like data, return them from other functions,
# and snap them together like LEGO bricks. Today you'll build a
# compose pipeline that chains text transformations elegantly.
#
# 🎯 YOUR MISSION:
# 1) apply_twice(func, value): applies func to value, then applies func to that result
# 2) compose(f, g): returns new function h where h(x) = f(g(x))
# 3) Build a text pipeline: strip → lowercase → remove_punctuation → split_words composed together
# 4) functools.partial: make_adder(5) = partial(add, 5)
# 5) Show partial on a formatting function
#
# 💡 HINT: compose(f, g)(x) means "run g first, then feed its result into f".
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
from functools import partial, reduce
from operator import add


# ── 1: apply_twice ───────────────────────────────────
def apply_twice(func, value):
    """Apply func to value, then apply func to that result."""
    return func(func(value))

print("=== apply_twice ===")
print(apply_twice(lambda x: x * 2, 3))    # 3→6→12
print(apply_twice(lambda x: x + 10, 5))   # 5→15→25
print(apply_twice(str.upper, "hello"))     # already upper → still "HELLO"


# ── 2: compose(f, g) — f after g ─────────────────────
def compose(f, g):
    """Return h such that h(x) = f(g(x))."""
    def h(x):
        return f(g(x))
    return h

def compose_many(*funcs):
    """Compose an arbitrary number of functions right-to-left."""
    return reduce(compose, funcs)

print("\n=== compose ===")
add1  = lambda x: x + 1
times3 = lambda x: x * 3

add1_then_times3 = compose(times3, add1)   # times3(add1(x))
times3_then_add1 = compose(add1, times3)   # add1(times3(x))

print(f"compose(times3, add1)(4)  = {add1_then_times3(4)}")  # (4+1)*3 = 15
print(f"compose(add1, times3)(4)  = {times3_then_add1(4)}")  # (4*3)+1 = 13


# ── 3: Text processing pipeline ──────────────────────
def strip_text(text):
    return text.strip()

def to_lowercase(text):
    return text.lower()

def remove_punctuation(text):
    translator = str.maketrans("", "", string.punctuation)
    return text.translate(translator)

def split_words(text):
    return text.split()

# Compose right-to-left: strip → lowercase → remove_punct → split
tokenize = compose_many(split_words, remove_punctuation, to_lowercase, strip_text)

messy = "   Hello, World! This is a DEMO of Python's power.   "
print("\n=== Text Pipeline ===")
print(f"Input  : '{messy[:40]}...'")
print(f"Output : {tokenize(messy)}")

# You can also compose just two stages and reuse them:
normalize = compose(to_lowercase, strip_text)
clean_and_split = compose(split_words, normalize)
print(f"clean_and_split: {clean_and_split('  Quick Brown FOX  ')}")


# ── 4: functools.partial ─────────────────────────────
print("\n=== functools.partial ===")

# Specialise a generic add function
make_adder = lambda n: partial(add, n)
add5  = make_adder(5)
add10 = make_adder(10)

print(f"add5(3)   = {add5(3)}")    # 8
print(f"add10(3)  = {add10(3)}")   # 13
print(f"add5(100) = {add5(100)}")  # 105


# ── 5: partial on a formatting function ──────────────
def format_entry(label, value, width=20, fill_char="."):
    """Format a label-value pair with padding."""
    label_part = f"{label:{fill_char}<{width}}"
    return f"{label_part} {value}"

# Specialise for a specific report style:
report_row = partial(format_entry, width=25, fill_char="-")
invoice_row = partial(format_entry, width=15, fill_char=" ")

print("\n=== Partial Formatting ===")
print(report_row("Subtotal", "$120.00"))
print(report_row("Tax (8%)", "$ 9.60"))
print(report_row("Total", "$129.60"))

print()
print(invoice_row("Name", "Alice"))
print(invoice_row("Plan", "Premium"))

# ── Bonus: pipeline with partial ─────────────────────
# Build a "truncate and pad" formatter from partials
truncate = partial(lambda n, s: s[:n], 20)
pad_right = partial(lambda w, s: s.ljust(w), 30)
format_cell = compose(pad_right, truncate)

items = ["Short", "A much longer string that exceeds twenty chars", "Medium length one"]
print("\n=== Truncate + Pad Pipeline ===")
for item in items:
    print(f"|{format_cell(item)}|")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ higher-order function — a function that takes or returns another function
# ✅ compose — chains two functions so the output of one feeds the next
# ✅ functools.partial — freezes some arguments, returning a specialised function
# ✅ pipeline pattern — compose_many chains unlimited steps cleanly
#
# 🔗 BUILDS ON: Exercise 149 — Pure Functions (pipelines only work cleanly with pure functions)
# 🚀 NEXT: Exercise 151 — The Inventory Ledger (Module 04: Data Vaults)
