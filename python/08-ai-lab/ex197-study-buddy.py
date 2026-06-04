# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 197: The Study Buddy
# MODULE: AI Lab | TOPIC: Anthropic SDK, Educational App, File Output
# ═══════════════════════════════════════════════════════
#
# ─────────────────────────────────────────────
# 🔑 SETUP:
# 1. pip install anthropic
# 2. export ANTHROPIC_API_KEY="your-key-here"
#    (Get free key at console.anthropic.com)
# ─────────────────────────────────────────────
#
# 📖 THE STORY:
# Your AI flashcard generator turns any topic into a complete study session.
# Tell it what you're learning and how advanced you are, and it creates
# 5 flashcards, quizzes you one by one, grades your answers with AI
# intelligence (not just exact-match string comparison), and saves
# everything to a file for offline review.
#
# 🎯 YOUR MISSION:
# 1) Ask user for topic and difficulty level (beginner/intermediate/advanced)
# 2) Generate 5 flashcards: Q, A, and a one-word HINT per card
# 3) Show cards one at a time (press Enter to advance)
# 4) Quiz mode: show question only, user types answer, Claude grades it
# 5) Save cards to flashcards_{topic}.txt
#
# 💡 HINT: For grading, ask Claude to reply with "CORRECT", "PARTIAL", or
#          "INCORRECT" on the first line — then the rest is the explanation.
#          This makes parsing simple and grading nuanced.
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
import anthropic
import os
import sys
import re

def check_api_key():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY not set.")
        print("   Run: export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)

check_api_key()

client = anthropic.Anthropic()

# ─── Flashcard Generation ───────────────────────────────────────────────────

CARD_PROMPT = """Generate exactly 5 flashcards on the topic: "{topic}"
Difficulty level: {difficulty}

Format each card EXACTLY like this (no extra text):

CARD 1
Q: [question]
A: [answer — 1-2 sentences]
HINT: [one-word hint]

CARD 2
Q: [question]
A: [answer — 1-2 sentences]
HINT: [one-word hint]

[continue through CARD 5]

Make the questions progressively harder. Keep answers concise."""

def generate_flashcards(topic: str, difficulty: str) -> list[dict]:
    """Ask Claude to generate 5 flashcards and parse them."""
    prompt = CARD_PROMPT.format(topic=topic, difficulty=difficulty)
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return parse_flashcards(message.content[0].text)

def parse_flashcards(raw: str) -> list[dict]:
    """Parse CARD N / Q: / A: / HINT: format into a list of dicts."""
    cards = []
    current = {}
    for line in raw.splitlines():
        line = line.strip()
        if re.match(r"^CARD \d+$", line):
            if current.get("q"):
                cards.append(current)
            current = {}
        elif line.startswith("Q:"):
            current["q"] = line[2:].strip()
        elif line.startswith("A:"):
            current["a"] = line[2:].strip()
        elif line.startswith("HINT:"):
            current["hint"] = line[5:].strip()
    if current.get("q"):
        cards.append(current)
    return cards[:5]  # return at most 5

# ─── Quiz Grading ───────────────────────────────────────────────────────────

GRADE_PROMPT = """A student answered a flashcard question. Grade their answer.

Question: {question}
Correct Answer: {correct_answer}
Student's Answer: {student_answer}

Reply in this EXACT format:
VERDICT: [CORRECT / PARTIAL / INCORRECT]
FEEDBACK: [One sentence explaining the grade and what the student got right or wrong]"""

def grade_answer(card: dict, student_answer: str) -> tuple[str, str]:
    """Ask Claude to grade the student's answer. Returns (verdict, feedback)."""
    prompt = GRADE_PROMPT.format(
        question=card["q"],
        correct_answer=card["a"],
        student_answer=student_answer,
    )
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = message.content[0].text
    verdict  = "INCORRECT"
    feedback = raw

    for line in raw.splitlines():
        if line.startswith("VERDICT:"):
            verdict = line.split(":", 1)[1].strip().upper()
        elif line.startswith("FEEDBACK:"):
            feedback = line.split(":", 1)[1].strip()
    return verdict, feedback

def verdict_emoji(verdict: str) -> str:
    return {"CORRECT": "✅", "PARTIAL": "🟡", "INCORRECT": "❌"}.get(verdict, "❓")

# ─── Study Session ──────────────────────────────────────────────────────────

def study_mode(cards: list[dict]):
    """Show all 5 cards; user presses Enter to advance."""
    print("\n📖 STUDY MODE — Review all cards first")
    print("Press Enter to advance to the next card.\n")
    for i, card in enumerate(cards, 1):
        input(f"  [Press Enter for Card {i}]")
        print(f"\n  ┌─────────────────────────────────────────┐")
        print(f"  │  Card {i}/5                                │")
        print(f"  │  Q: {card['q'][:40]:<40} │")
        print(f"  │                                         │")
        print(f"  │  A: {card['a'][:40]:<40} │")
        if len(card['a']) > 40:
            print(f"  │     {card['a'][40:80]:<40} │")
        print(f"  │  💡 Hint: {card.get('hint', '?'):<32} │")
        print(f"  └─────────────────────────────────────────┘")

def quiz_mode(cards: list[dict]) -> tuple[int, int, int]:
    """Quiz the user on all 5 cards. Returns (correct, partial, incorrect)."""
    print("\n\n🧠 QUIZ MODE — Time to test yourself!")
    print("Type your answer and press Enter.\n")

    correct = partial = incorrect = 0

    for i, card in enumerate(cards, 1):
        print(f"  Question {i}/5: {card['q']}")
        if input("  Need a hint? (y/n): ").strip().lower() == "y":
            print(f"  💡 Hint: {card.get('hint', '?')}\n")
        user_answer = input("  Your answer: ").strip()

        if not user_answer:
            user_answer = "(no answer)"

        print("  ⏳ Grading...")
        verdict, feedback = grade_answer(card, user_answer)
        emoji = verdict_emoji(verdict)
        print(f"\n  {emoji} {verdict}")
        print(f"  📝 {feedback}")
        print(f"  ✅ Correct answer: {card['a']}\n")

        if verdict == "CORRECT":
            correct += 1
        elif verdict == "PARTIAL":
            partial += 1
        else:
            incorrect += 1

    return correct, partial, incorrect

def save_cards(cards: list[dict], topic: str, difficulty: str):
    """Save flashcards to a .txt file."""
    filename = f"flashcards_{topic.lower().replace(' ', '_')}.txt"
    with open(filename, "w") as f:
        f.write(f"Flashcards: {topic} ({difficulty})\n")
        f.write("=" * 50 + "\n\n")
        for i, card in enumerate(cards, 1):
            f.write(f"Card {i}\n")
            f.write(f"Q: {card['q']}\n")
            f.write(f"A: {card['a']}\n")
            f.write(f"Hint: {card.get('hint', '')}\n\n")
    print(f"💾 Saved to: {filename}")

# ─── Main ───────────────────────────────────────────────────────────────────

print("📚 STUDY BUDDY — AI Flashcard Generator")
print("=" * 50)

topic = input("\nWhat topic do you want to study? ").strip() or "Python functions"
difficulty = input("Difficulty (beginner/intermediate/advanced): ").strip().lower()
if difficulty not in ("beginner", "intermediate", "advanced"):
    difficulty = "intermediate"

print(f"\n⏳ Generating 5 flashcards on '{topic}' ({difficulty})...")

try:
    cards = generate_flashcards(topic, difficulty)
    print(f"✅ Generated {len(cards)} flashcards!\n")

    if not cards:
        print("❌ Failed to parse flashcards. Check the raw output above.")
        sys.exit(1)

    study_mode(cards)
    correct, partial, incorrect = quiz_mode(cards)

    # Results
    score = correct + (partial * 0.5)
    total = len(cards)
    pct   = int(score / total * 100)

    print(f"\n{'=' * 50}")
    print(f"📊 QUIZ RESULTS")
    print(f"{'=' * 50}")
    print(f"  ✅ Correct  : {correct}")
    print(f"  🟡 Partial  : {partial}")
    print(f"  ❌ Incorrect: {incorrect}")
    print(f"  🏆 Score    : {score:.1f}/{total}  ({pct}%)")

    if pct >= 90:
        print("  🎉 Outstanding! You've mastered this topic.")
    elif pct >= 70:
        print("  👍 Good job! Review the incorrect cards once more.")
    else:
        print("  📖 Keep studying — run this again after reviewing!")

    save = input("\nSave flashcards to file? (y/n): ").strip().lower()
    if save == "y":
        save_cards(cards, topic, difficulty)

except anthropic.APIError as e:
    print(f"❌ API error: {e}")
    sys.exit(1)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ AI-powered grading — Claude understands partial credit; "list" and "array" are both right
# ✅ Multi-step AI apps — generate → study → quiz → grade → save is a real app flow
# ✅ Regex for parsing — re.match(r"^CARD \d+$") detects section headers reliably
# ✅ Scores with partial credit — 0.5 per partial answer, not just binary right/wrong
#
# 🔗 BUILDS ON: Exercise 195 (code in prompts), Exercise 193 (structured parsing)
# 🚀 NEXT: Exercise 198 — The Document Q&A
