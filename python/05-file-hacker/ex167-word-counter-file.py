# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 167: The Word Counter
# MODULE: File Hacker | TOPIC: File Reading, Text Analysis
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Prestige Publishing just hired you as their manuscript analyst.
# Authors submit .txt files and expect a detailed breakdown before editing begins.
# Your tool counts words, lines, characters, and paragraphs — and even tells
# authors exactly how long it will take the average reader to finish their book.
#
# 🎯 YOUR MISSION:
# 1) Create a sample manuscript.txt (write 10+ lines of varied text)
# 2) Count: total words, unique words, total lines, blank lines,
#    characters with spaces, characters without spaces
# 3) Estimate reading time (average reader: 200 words per minute)
# 4) Find the top 5 most frequent words (ignoring common stopwords)
# 5) Print a beautiful formatted analysis report
#
# 💡 HINT: Use .lower() before counting words so "The" and "the" count as the same word.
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
import re
from collections import Counter

MANUSCRIPT = "manuscript.txt"

# ── STEP 1: Create sample manuscript ──────────────────────────────────────────
sample_text = """The Art of Clean Code

Writing clean code is not just about making programs work. It is about making
programs that are readable, maintainable, and a joy to work with. Every line
of code is written once but read many times. The author of code is not just
talking to the computer — they are talking to the next developer who reads it.

Clean code follows the principle of least surprise. Functions do exactly what
their name suggests. Variables are named clearly. No magic numbers lurk in
dark corners of the codebase.

The best code is often the code that was deleted. Simplicity is the ultimate
sophistication. When you remove a feature, you remove the bugs that would have
lived in it. Every line you write is a line you must someday maintain.

Code reviews are not about finding fault. They are about sharing knowledge,
building team standards, and catching the edge cases that tired minds miss at
two in the morning. A great code review is a conversation, not a judgment.

Testing is not a chore — it is documentation that proves itself. A test suite
that passes tells a story: this system behaves as intended. When tests fail,
they are specific about exactly which expectation was broken and why.

The journey from beginner to expert is measured not in years, but in the
number of bugs you have debugged, the number of designs you have rethought,
and the number of times you have looked at old code and known exactly how to
make it better. Write code every day. Read code every day. Ship and learn.
"""

with open(MANUSCRIPT, "w") as f:
    f.write(sample_text)

print(f"✅ {MANUSCRIPT} created\n")

# ── STEP 2: Count everything ───────────────────────────────────────────────────
with open(MANUSCRIPT, "r") as f:
    content = f.read()
    f.seek(0)
    lines = f.readlines()

# Line counts
total_lines = len(lines)
blank_lines = sum(1 for line in lines if line.strip() == "")
non_blank   = total_lines - blank_lines

# Character counts
chars_with_spaces    = len(content)
chars_without_spaces = len(content.replace(" ", "").replace("\n", ""))

# Word count
words_raw = content.split()
total_words = len(words_raw)

# Unique words (lowercase, stripped of punctuation)
clean_words = [re.sub(r"[^a-zA-Z']", "", w).lower() for w in words_raw]
clean_words = [w for w in clean_words if w]  # Remove empty strings
unique_words = set(clean_words)

# Paragraphs (separated by blank lines)
paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]

# ── STEP 3: Reading time ───────────────────────────────────────────────────────
WPM = 200
total_seconds = (total_words / WPM) * 60
minutes = int(total_seconds // 60)
seconds = int(total_seconds % 60)

# ── STEP 4: Top 5 words (excluding stopwords) ─────────────────────────────────
STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to",
    "for", "of", "with", "is", "are", "was", "were", "be", "been",
    "it", "its", "not", "that", "this", "they", "you", "we", "i",
    "have", "has", "do", "does", "from", "as", "by", "about", "just",
    "their", "what", "which", "who", "will", "no"
}

filtered_words = [w for w in clean_words if w not in STOPWORDS and len(w) > 2]
word_freq      = Counter(filtered_words)
top_5          = word_freq.most_common(5)

# ── STEP 5: Print formatted report ────────────────────────────────────────────
print("═" * 55)
print("  📚 MANUSCRIPT ANALYSIS REPORT")
print("  Prestige Publishing — Editorial Tools v3.0")
print("═" * 55)

print(f"\n  FILE: {MANUSCRIPT}")
print(f"\n  ─── STRUCTURE ───────────────────────────────")
print(f"  Total lines         : {total_lines:>8,}")
print(f"  Blank lines         : {blank_lines:>8,}")
print(f"  Content lines       : {non_blank:>8,}")
print(f"  Paragraphs          : {len(paragraphs):>8,}")

print(f"\n  ─── WORDS ───────────────────────────────────")
print(f"  Total words         : {total_words:>8,}")
print(f"  Unique words        : {len(unique_words):>8,}")
print(f"  Vocabulary richness : {len(unique_words)/total_words*100:>7.1f}%")

print(f"\n  ─── CHARACTERS ──────────────────────────────")
print(f"  With spaces         : {chars_with_spaces:>8,}")
print(f"  Without spaces      : {chars_without_spaces:>8,}")

print(f"\n  ─── READING TIME ────────────────────────────")
print(f"  At {WPM} words/min : {minutes} min {seconds} sec")

print(f"\n  ─── TOP 5 KEYWORDS ──────────────────────────")
for i, (word, count) in enumerate(top_5, 1):
    bar = "█" * count
    print(f"  {i}. {word:<15} {bar} ({count}x)")

print("\n" + "═" * 55)
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ re.sub() for text cleaning — remove punctuation without destroying contractions
# ✅ set() for unique words — instant deduplication of any iterable
# ✅ Counter.most_common(n) — top-N elements with counts in one call
# ✅ f.seek(0) — rewind a file pointer back to the start for a second read
# ✅ String split("\n\n") — splits on double newlines to find paragraphs

# 🔗 BUILDS ON: Exercise 164 — Log Analyzer (Counter, file reading, parsing)
# 🚀 NEXT: Exercise 168 — The Data Migrator
