# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 157: The Comprehension Lab
# MODULE: Data Vaults | TOPIC: List/Dict/Set Comprehensions
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're refactoring a legacy codebase full of verbose for-loops.
# Your mission is to replace each one with an elegant comprehension,
# proving that Python's one-liners can be both more readable AND
# more performant than their multi-line equivalents.
#
# 🎯 YOUR MISSION:
# 1) List comp: squares of even numbers 1-20
# 2) Nested list comp: 12×12 multiplication table as 2D list
# 3) Dict comp: {word: len(word) for word in sentence}
# 4) Set comp: unique first letters from a word list
# 5) Conditional comp: fizzbuzz as a list
# 6) For EACH: show equivalent for-loop FIRST, then the comprehension
#
# 💡 HINT: [expr for item in iterable if condition] — the if clause is optional.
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

# ── 1: Squares of even numbers 1-20 ──────────────────
print("=== 1: Even Squares ===")

# For-loop version:
even_squares_loop = []
for n in range(1, 21):
    if n % 2 == 0:
        even_squares_loop.append(n ** 2)

# Comprehension:
even_squares = [n ** 2 for n in range(1, 21) if n % 2 == 0]

print(f"Loop         : {even_squares_loop}")
print(f"Comprehension: {even_squares}")
assert even_squares_loop == even_squares


# ── 2: 12×12 multiplication table ────────────────────
print("\n=== 2: Multiplication Table ===")

# For-loop version:
table_loop = []
for row in range(1, 13):
    current_row = []
    for col in range(1, 13):
        current_row.append(row * col)
    table_loop.append(current_row)

# Nested comprehension:
table = [[row * col for col in range(1, 13)] for row in range(1, 13)]

assert table_loop == table
print("12×12 table built — sample: table[2][2] =", table[2][2])   # 3*3 = 9

# Pretty-print header and first 5 rows
header = "   " + "  ".join(f"{c:2}" for c in range(1, 13))
print(header)
for r_idx, row in enumerate(table[:5], 1):
    print(f"{r_idx:2} " + "  ".join(f"{v:2}" for v in row))
print("   ...")


# ── 3: Word → length dict ─────────────────────────────
print("\n=== 3: Word Length Dict ===")
sentence = "the quick brown fox jumps over the lazy dog"

# For-loop version:
word_len_loop = {}
for word in sentence.split():
    word_len_loop[word] = len(word)

# Dict comprehension:
word_len = {word: len(word) for word in sentence.split()}

assert word_len_loop == word_len
print(word_len)


# ── 4: Unique first letters ───────────────────────────
print("\n=== 4: Unique First Letters ===")
words = ["apple", "banana", "avocado", "cherry", "blueberry", "apricot", "coconut"]

# For-loop version:
first_letters_loop = set()
for word in words:
    first_letters_loop.add(word[0])

# Set comprehension:
first_letters = {word[0] for word in words}

assert first_letters_loop == first_letters
print(f"Loop         : {sorted(first_letters_loop)}")
print(f"Comprehension: {sorted(first_letters)}")


# ── 5: FizzBuzz as a list ────────────────────────────
print("\n=== 5: FizzBuzz List ===")

# For-loop version:
fizzbuzz_loop = []
for n in range(1, 31):
    if n % 15 == 0:
        fizzbuzz_loop.append("FizzBuzz")
    elif n % 3 == 0:
        fizzbuzz_loop.append("Fizz")
    elif n % 5 == 0:
        fizzbuzz_loop.append("Buzz")
    else:
        fizzbuzz_loop.append(str(n))

# Conditional comprehension (ternary chain):
fizzbuzz = [
    "FizzBuzz" if n % 15 == 0 else
    "Fizz"     if n % 3  == 0 else
    "Buzz"     if n % 5  == 0 else
    str(n)
    for n in range(1, 31)
]

assert fizzbuzz_loop == fizzbuzz
print(fizzbuzz)


# ── Bonus: Generator expression (lazy evaluation) ────
print("\n=== Bonus: Generator vs List ===")
import sys

# List comp — materialises everything in memory now
squares_list = [x ** 2 for x in range(1_000_000)]

# Generator expression — evaluates lazily, item by item
squares_gen = (x ** 2 for x in range(1_000_000))

print(f"List comp memory  : {sys.getsizeof(squares_list):>10,} bytes")
print(f"Generator memory  : {sys.getsizeof(squares_gen):>10,} bytes  (always tiny!)")
print(f"Same values? {next(squares_gen) == squares_list[0]} and {list(squares_gen)[1] == squares_list[2]}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ list comprehension — [expr for x in iterable if cond] replaces append loops
# ✅ dict comprehension — {k: v for ...} builds dicts in one expression
# ✅ set comprehension — {expr for ...} deduplicates automatically
# ✅ nested comprehension — outer loop = leftmost for; inner = rightmost
# ✅ generator expression — () instead of [] gives lazy O(1)-memory iteration
#
# 🔗 BUILDS ON: Exercise 156 — Nested dicts; iteration patterns
# 🚀 NEXT: Exercise 158 — The Sorted Phonebook
