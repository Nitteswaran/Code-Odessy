# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 128: The Word Sculptor
# MODULE: Python Bootcamp | TOPIC: String Indexing, Slicing, Iteration
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# A cipher system needs to manipulate strings at the character level.
# You'll carve through a string like a sculptor — extracting specific
# characters, reversing sections, and building new strings from raw
# pieces. Every index and slice must be intentional and precise.
#
# 🎯 YOUR MISSION:
# Use word = "programming"
# 1) Print the first and last character
# 2) Print every other character (step slicing)
# 3) Print the word in reverse
# 4) Extract "gram" using slicing
# 5) Print each character on its own line with its index
# 6) Count unique characters
#
# 💡 HINT: word[-1] is the last character. word[::-1] reverses the string.
#    set(word) gives you unique characters instantly.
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
word = "programming"

print("=" * 45)
print("      🔪 WORD SCULPTOR — DISSECTION LOG")
print("=" * 45)

# 1) First and last character
print(f"\n  Word            : '{word}'")
print(f"  First character : '{word[0]}'   (index 0)")
print(f"  Last character  : '{word[-1]}'   (index -1 = {len(word)-1})")

# 2) Every other character
every_other = word[::2]
print(f"\n  Every other char: '{every_other}'   (step = 2)")

# 3) Reversed
reversed_word = word[::-1]
print(f"  Reversed        : '{reversed_word}'   (step = -1)")

# 4) Extract "gram" — positions 3 to 7
extract = word[3:7]
print(f"\n  Slice [3:7]     : '{extract}'")
print(f"  (That's 'gram' — found it!)")

# 5) Character-by-character with index
print(f"\n  ── Character Map ──────────────────────")
print(f"  {'IDX':<6} {'CHAR':<8} {'ASCII'}")
print(f"  {'───':<6} {'────':<8} {'─────'}")
for idx, char in enumerate(word):
    print(f"  {idx:<6} '{char}'{'':5} {ord(char)}")

# 6) Unique characters
unique_chars = sorted(set(word))
print(f"\n  ── Unique Characters ──────────────────")
print(f"  Total chars  : {len(word)}")
print(f"  Unique chars : {len(unique_chars)}")
print(f"  Letters      : {unique_chars}")
print("=" * 45)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Indexing — word[0] is the first char; word[-1] is the last
# ✅ Slicing — word[start:stop:step] cuts out any part of a string
# ✅ enumerate() — pairs each element with its index in a for loop
# ✅ set() — removes duplicates instantly, giving you unique items
#
# 🔗 BUILDS ON: Exercise 127 — Loops and print
# 🚀 NEXT: Exercise 129 — The Number Formatter
