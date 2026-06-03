# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 154: The Word Frequency Map
# MODULE: Data Vaults | TOPIC: Dicts for Counting, Counter, Sorting
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building a text analytics engine for a publishing house.
# First you'll count word frequencies the manual way so you truly
# understand the pattern, then redo it with Counter to see how
# Python distills the same logic into a single elegant call.
#
# 🎯 YOUR MISSION:
# 1) Sample paragraph (at least 50 words)
# 2) Manual count: clean text → split → dict with get(word, 0) + 1
# 3) Counter version: Counter(words) — compare results
# 4) Top 10 most frequent words
# 5) Words appearing exactly once (hapax legomena)
# 6) "Word cloud": print each word repeated by its frequency count
#
# 💡 HINT: freq[word] = freq.get(word, 0) + 1  is the canonical manual counting pattern.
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
from collections import Counter

# ── 1: Sample paragraph (60+ words) ─────────────────
text = """
To be or not to be that is the question whether tis nobler in the mind to suffer
the slings and arrows of outrageous fortune or to take arms against a sea of troubles
and by opposing end them to die to sleep no more and by a sleep to say we end
the heartache and the thousand natural shocks that flesh is heir to tis a consummation
devoutly to be wished to die to sleep to sleep perchance to dream
"""


# ── Helper: clean and tokenize ────────────────────────
def clean_words(raw):
    translator = str.maketrans("", "", string.punctuation)
    return raw.lower().translate(translator).split()

words = clean_words(text)
print(f"Total words (with repeats): {len(words)}")


# ── 2: Manual frequency count ────────────────────────
manual_freq = {}
for word in words:
    manual_freq[word] = manual_freq.get(word, 0) + 1


# ── 3: Counter version ────────────────────────────────
counter_freq = Counter(words)

# Verify they match
assert manual_freq == dict(counter_freq), "Results should be identical!"
print("Manual dict  == Counter: ✓  (results match)")


# ── 4: Top 10 most frequent ───────────────────────────
print("\n=== Top 10 Most Frequent Words ===")
top10 = counter_freq.most_common(10)
for rank, (word, count) in enumerate(top10, 1):
    bar = "█" * count
    print(f"  {rank:>2}. {word:<12} {count:>3}  {bar}")


# ── 5: Hapax legomena (words appearing exactly once) ─
hapax = sorted(word for word, count in counter_freq.items() if count == 1)
print(f"\n=== Hapax Legomena ({len(hapax)} words — appear exactly once) ===")
print("  " + ", ".join(hapax))


# ── 6: Text word cloud simulation ────────────────────
# Scale: repeat each word proportional to its frequency
print("\n=== Word Cloud Simulation ===")
# Only show words with freq >= 2 for readability
cloud_words = [(w, c) for w, c in counter_freq.items() if c >= 2]
cloud_words.sort(key=lambda t: t[1], reverse=True)

cloud_line = []
for word, count in cloud_words:
    # Repeat word 'count' times, separated by spaces
    cloud_line.extend([word] * count)

# Print in rows of ~80 characters
row, current_len = [], 0
for token in cloud_line:
    if current_len + len(token) + 1 > 80:
        print("  " + " ".join(row))
        row, current_len = [], 0
    row.append(token)
    current_len += len(token) + 1
if row:
    print("  " + " ".join(row))


# ── Summary statistics ────────────────────────────────
print(f"\n=== Summary ===")
print(f"  Unique words      : {len(counter_freq)}")
print(f"  Hapax legomena    : {len(hapax)}")
print(f"  Most frequent     : '{top10[0][0]}' ({top10[0][1]}×)")
print(f"  Vocabulary density: {len(counter_freq) / len(words):.1%}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ dict.get(key, default) — safely retrieve a value, returning default if missing
# ✅ Counter — drop-in dict subclass that counts hashable items automatically
# ✅ .most_common(n) — returns the n highest-frequency (word, count) pairs
# ✅ hapax legomena — words appearing once; useful in stylometry and NLP
#
# 🔗 BUILDS ON: Exercise 153 — Sorting and grouping patterns
# 🚀 NEXT: Exercise 155 — The Stack and Queue
