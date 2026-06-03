# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 152: The Unique Collector
# MODULE: Data Vaults | TOPIC: Sets, Set Operations
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your text analysis tool compares two documents to find shared
# vocabulary, exclusive terms, and combined unique words.
# Python sets make these operations single-line expressions —
# the mathematical beauty of set theory, right in your code.
#
# 🎯 YOUR MISSION:
# 1) Two paragraphs of text
# 2) Tokenize each: lower(), strip punctuation (str.translate), split()
# 3) Convert to sets
# 4) intersection (&): words in both documents
# 5) only_a (- operator): words only in document A
# 6) only_b: words only in document B
# 7) union (|): all unique words across both
# 8) Print counts for each operation
# 9) Most "exclusive" 5 words per document
#
# 💡 HINT: str.maketrans("", "", string.punctuation) builds a punctuation-removal table.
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

# ── 1: Two documents ─────────────────────────────────
doc_a = """
Python is a high-level, general-purpose programming language known for its clear
syntax and readability. Python supports multiple programming paradigms, including
structured, object-oriented, and functional programming. It features dynamic typing,
garbage collection, and a large standard library. Python is widely used in data science,
machine learning, web development, and automation scripts.
"""

doc_b = """
JavaScript is a lightweight, interpreted programming language with first-class
functions. JavaScript is most well-known as the scripting language for Web pages,
but it is also used in many non-browser environments such as Node.js. JavaScript
supports object-oriented programming and functional programming styles. It features
dynamic typing, prototype-based inheritance, and event-driven programming.
"""


# ── 2: Tokenizer ──────────────────────────────────────
def tokenize(text):
    """Lowercase, strip punctuation, split into words, remove empties."""
    translator = str.maketrans("", "", string.punctuation)
    return text.lower().translate(translator).split()


# ── 3: Convert to sets ───────────────────────────────
words_a = set(tokenize(doc_a))
words_b = set(tokenize(doc_b))

print(f"Document A — unique words: {len(words_a)}")
print(f"Document B — unique words: {len(words_b)}")


# ── 4-7: Set operations ───────────────────────────────
shared    = words_a & words_b         # intersection
only_a    = words_a - words_b         # difference A
only_b    = words_b - words_a         # difference B
all_words = words_a | words_b         # union
symmetric = words_a ^ words_b         # symmetric difference (exclusive to either)

print(f"\nShared vocabulary    (&): {len(shared)} words")
print(f"Only in document A   (-): {len(only_a)} words")
print(f"Only in document B   (-): {len(only_b)} words")
print(f"All unique words     (|): {len(all_words)} words")
print(f"Symmetric difference (^): {len(symmetric)} words")


# ── 8: Display details ────────────────────────────────
print("\n── Shared Words ──────────────────────────────────")
print(sorted(shared))

print("\n── Only in Doc A ─────────────────────────────────")
print(sorted(only_a))

print("\n── Only in Doc B ─────────────────────────────────")
print(sorted(only_b))


# ── 9: Most "exclusive" 5 words per document ─────────
# Proxy for "exclusivity": words not found in the other doc,
# sorted by length (longer = more distinctive / technical)
top_a = sorted(only_a, key=len, reverse=True)[:5]
top_b = sorted(only_b, key=len, reverse=True)[:5]

print("\n── Most Exclusive Words ──────────────────────────")
print(f"Doc A top-5: {top_a}")
print(f"Doc B top-5: {top_b}")


# ── Bonus: subset / superset checks ──────────────────
common_tech = {"programming", "language", "functions", "dynamic"}
print(f"\nIs common_tech a subset of shared? {common_tech.issubset(shared)}")
print(f"Do doc_a and doc_b overlap?        {not words_a.isdisjoint(words_b)}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ set — an unordered collection of unique elements; duplicates are silently dropped
# ✅ & | - ^ — intersection, union, difference, symmetric difference operators
# ✅ str.translate — efficient way to strip an entire character class at once
# ✅ issubset / isdisjoint — membership relationship tests between sets
#
# 🔗 BUILDS ON: Exercise 151 — Inventory Ledger (dict-based collections)
# 🚀 NEXT: Exercise 153 — The Coordinate Vault
