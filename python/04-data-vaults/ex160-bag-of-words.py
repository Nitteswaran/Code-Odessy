# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 160: The Bag of Words
# MODULE: Data Vaults | TOPIC: NLP Basics, Dict, Counter, Cosine Similarity
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# The Bag of Words model is the foundation of text classification in NLP.
# It converts sentences into word frequency dicts, ignoring word order.
# You'll implement it from scratch and compute cosine similarity to
# prove that related texts score higher than unrelated ones.
#
# 🎯 YOUR MISSION:
# 1) Two related sentences + one unrelated sentence
# 2) tokenize(text): lowercase, strip punctuation, split
# 3) bag_of_words(text): Counter of tokens
# 4) term_frequency(bow): normalize by total word count
# 5) shared_vocabulary(bow1, bow2): intersection of keys
# 6) Cosine similarity: sum(tf1[w]*tf2[w] for w in shared) / (sqrt(sq1) * sqrt(sq2))
# 7) Show sentence1 is more similar to sentence2 than to the unrelated sentence
#
# 💡 HINT: math.sqrt(sum(v**2 for v in tf.values())) gives the vector magnitude.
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
import math
from collections import Counter

# ── 1: Three sentences ───────────────────────────────
sent1 = "Python is a great programming language for data science and machine learning"
sent2 = "Machine learning and data science use Python as their primary programming language"
sent3 = "The chef prepared a magnificent feast with fresh ingredients from the garden"


# ── 2: Tokenize ───────────────────────────────────────
def tokenize(text):
    """Lowercase, strip punctuation, return list of tokens."""
    translator = str.maketrans("", "", string.punctuation)
    return text.lower().translate(translator).split()


# ── 3: Bag of Words ───────────────────────────────────
def bag_of_words(text):
    """Return a Counter of token frequencies."""
    return Counter(tokenize(text))


# ── 4: Term Frequency (normalised) ───────────────────
def term_frequency(bow):
    """Normalise raw counts by total word count → relative frequencies."""
    total = sum(bow.values())
    return {word: count / total for word, count in bow.items()}


# ── 5: Shared vocabulary ─────────────────────────────
def shared_vocabulary(bow1, bow2):
    """Return the set of words appearing in both bags."""
    return set(bow1.keys()) & set(bow2.keys())


# ── 6: Cosine similarity ─────────────────────────────
def cosine_similarity(text_a, text_b):
    """
    Compute the cosine similarity between two texts.
    Returns a value in [0, 1] where 1 = identical word distribution.
    """
    bow_a = bag_of_words(text_a)
    bow_b = bag_of_words(text_b)

    tf_a = term_frequency(bow_a)
    tf_b = term_frequency(bow_b)

    shared = shared_vocabulary(bow_a, bow_b)
    if not shared:
        return 0.0

    dot_product = sum(tf_a[w] * tf_b[w] for w in shared)
    mag_a = math.sqrt(sum(v ** 2 for v in tf_a.values()))
    mag_b = math.sqrt(sum(v ** 2 for v in tf_b.values()))

    if mag_a == 0 or mag_b == 0:
        return 0.0

    return dot_product / (mag_a * mag_b)


# ── Demo ──────────────────────────────────────────────
bow1 = bag_of_words(sent1)
bow2 = bag_of_words(sent2)
bow3 = bag_of_words(sent3)

print("=== Bag of Words ===")
print(f"Sentence 1: {dict(bow1)}")
print(f"\nSentence 2: {dict(bow2)}")
print(f"\nSentence 3: {dict(bow3)}")

print("\n=== Term Frequencies ===")
tf1 = term_frequency(bow1)
for word, freq in sorted(tf1.items(), key=lambda x: -x[1]):
    print(f"  {word:<15} {freq:.3f}")

print("\n=== Shared Vocabularies ===")
shared_12 = shared_vocabulary(bow1, bow2)
shared_13 = shared_vocabulary(bow1, bow3)
print(f"Sent1 ∩ Sent2: {sorted(shared_12)}")
print(f"Sent1 ∩ Sent3: {sorted(shared_13)}")

print("\n=== Cosine Similarities ===")
sim_12 = cosine_similarity(sent1, sent2)
sim_13 = cosine_similarity(sent1, sent3)
sim_23 = cosine_similarity(sent2, sent3)

print(f"sent1 vs sent2 (related)  : {sim_12:.4f}  {'← more similar' if sim_12 > sim_13 else ''}")
print(f"sent1 vs sent3 (unrelated): {sim_13:.4f}")
print(f"sent2 vs sent3 (unrelated): {sim_23:.4f}")

assert sim_12 > sim_13, "sent1 should be more similar to sent2 than to sent3"
assert sim_12 > sim_23, "sent1 should be more similar to sent2 than to sent3"
print("\nAssertions passed: related texts score higher than unrelated  ✓")

# ── Bonus: self-similarity is always 1.0 ─────────────
self_sim = cosine_similarity(sent1, sent1)
print(f"\nSelf-similarity of sent1: {self_sim:.4f}  (always 1.0)")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ bag of words — represents text as an unordered word frequency map
# ✅ term frequency — normalise raw counts so short/long texts are comparable
# ✅ cosine similarity — dot product of TF vectors divided by product of magnitudes
# ✅ shared vocabulary — intersection of two Counter key-sets drives the similarity
#
# 🔗 BUILDS ON: Exercise 159 — Dict of lists; Exercise 154 — Counter and word counts
# 🚀 NEXT: Exercise 161 — Module 05: File Hacker
