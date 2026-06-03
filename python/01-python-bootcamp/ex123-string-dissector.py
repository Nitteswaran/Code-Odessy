# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 123: The String Dissector
# MODULE: Python Bootcamp | TOPIC: String Methods
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the text-processing module for a data-cleaning
# pipeline. Raw data arrives messy — trailing spaces, inconsistent
# casing, unwanted words. You need to master every major string
# method so you can scrub any text that comes through.
#
# 🎯 YOUR MISSION:
# Use sample = "  Hello, World! This is Python.  "
# 1) .strip() — remove leading/trailing whitespace
# 2) .upper() and .lower() — change case
# 3) .title() — title-case the string
# 4) .replace("Python", "Magic") — swap a word
# 5) .split(" ") — split into a list of words
# 6) .count("l") — count occurrences of a letter
# 7) .startswith("Hello") — check the beginning (use stripped version)
# 8) .find("World") — find index of a substring
# 9) Log each result with a clear label
#
# 💡 HINT: Methods can be chained: sample.strip().upper()
#    .find() returns -1 if the substring isn't found.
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
sample = "  Hello, World! This is Python.  "

print("=" * 55)
print("         🔬 STRING DISSECTOR — LAB RESULTS")
print("=" * 55)

print(f"\n  Original   : '{sample}'")
print(f"\n  .strip()   : '{sample.strip()}'")
print(f"  .upper()   : '{sample.strip().upper()}'")
print(f"  .lower()   : '{sample.strip().lower()}'")
print(f"  .title()   : '{sample.strip().title()}'")

replaced = sample.replace("Python", "Magic")
print(f"\n  .replace() : '{replaced.strip()}'")

words = sample.strip().split(" ")
print(f"\n  .split()   : {words}")
print(f"  Word count : {len(words)}")

l_count = sample.count("l")
print(f"\n  .count('l'): {l_count}  (letter 'l' appears {l_count} times)")

stripped = sample.strip()
starts = stripped.startswith("Hello")
print(f"\n  .startswith('Hello') : {starts}")

idx = sample.find("World")
print(f"  .find('World')       : index {idx}")
print(f"  Verify               : '{sample[idx:idx+5]}'")

print("\n" + "─" * 55)
print("  📋 CHAINING: strip → lower → replace → split")
pipeline = sample.strip().lower().replace("python", "code").split()
print(f"  Result: {pipeline}")
print("=" * 55)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ String methods — built-in tools called with dot notation on any string
# ✅ strip/upper/lower/title — clean and recase text in one call
# ✅ split() — breaks a string into a list of parts
# ✅ find() — locates a substring and returns its index (or -1 if absent)
#
# 🔗 BUILDS ON: Exercise 122 — Arithmetic and variables
# 🚀 NEXT: Exercise 124 — The Type Inspector
