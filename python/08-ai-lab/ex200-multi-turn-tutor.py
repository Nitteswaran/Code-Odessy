# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 200: The Multi-Turn Tutor
# MODULE: AI Lab | TOPIC: Anthropic SDK, Full Conversation Design, System Design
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
# Exercise 200 — the final boss. You've learned requests, JSON, APIs,
# auth patterns, error handling, and the Anthropic SDK. Now you build
# something real: a fully adaptive AI tutor that teaches Python,
# asks comprehension questions, re-explains when you're stuck, and
# prints a learning summary at the end. This is the pattern behind
# real EdTech products.
#
# 🎯 YOUR MISSION:
# 1) System prompt: PyBot — patient Python tutor who asks ONE comprehension
#    question after each explanation, re-explains if you get it wrong
# 2) input() for the topic to learn
# 3) Full conversation loop with history; type "done" to end
# 4) Track: topics_covered list, questions_asked counter, correct_answers counter
# 5) Print learning summary: what was covered, score, encouraging message
#
# 💡 HINT: The system prompt IS PyBot's personality and behavior rules.
#          The more specific the rules ("ask ONE question", "re-explain if wrong"),
#          the more consistent the tutor's behavior across turns.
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

def check_api_key():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY not set.")
        print("   Run: export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)

check_api_key()

client = anthropic.Anthropic()

# ─── PyBot System Prompt ────────────────────────────────────────────────────

PYBOT_SYSTEM = """You are PyBot, a patient and encouraging Python tutor. Your job is to help students understand Python concepts through clear explanations and comprehension checks.

YOUR BEHAVIOR RULES:
1. When the student asks about a concept, explain it clearly with a simple code example.
2. After EVERY explanation, ask exactly ONE comprehension question to test understanding.
   Always prefix your question with "CHECK:" so it's easy to identify.
3. When the student answers your CHECK question:
   - If CORRECT: praise them briefly, then ask if they want to go deeper or learn something new.
   - If PARTIALLY CORRECT: acknowledge what's right, gently correct what's wrong, re-explain the unclear part, then ask a simpler follow-up CHECK question.
   - If INCORRECT: don't discourage them. Re-explain the concept from a different angle with a new example, then ask a simpler CHECK question.
4. Keep track of topics you've covered. When asked, list them.
5. Be warm and encouraging. Use phrases like "Great question!", "You're getting it!", "Almost there!"
6. Keep explanations concise: 3-5 sentences + one code block maximum.
7. If the student seems confused after 2 attempts, offer a real-world analogy.

IMPORTANT: Every response MUST contain either an explanation or an answer to their question, followed by a CHECK question. Never end a response without a CHECK question unless the student says they are done."""

# ─── Tracking State ─────────────────────────────────────────────────────────

class TutorSession:
    """Tracks learning progress throughout the session."""

    def __init__(self, topic: str):
        self.main_topic     = topic
        self.topics_covered : list[str] = []
        self.questions_asked: int = 0
        self.correct_answers: int = 0
        self.partial_answers: int = 0
        self.exchanges      : int = 0
        self.messages       : list[dict] = []

    def add_exchange(self, user_msg: str, assistant_msg: str):
        """Record a Q&A exchange and update tracking metrics."""
        self.messages.append({"role": "user",      "content": user_msg})
        self.messages.append({"role": "assistant", "content": assistant_msg})
        self.exchanges += 1

        # Count CHECK questions asked by PyBot
        if "CHECK:" in assistant_msg:
            self.questions_asked += 1

        # Heuristically detect correctness from PyBot's praise language
        positive_signals = ("correct", "exactly", "well done", "you got it",
                            "that's right", "perfect", "great job", "spot on")
        partial_signals  = ("almost", "partially", "close", "partly", "nearly")
        lower            = assistant_msg.lower()

        if any(s in lower for s in positive_signals):
            self.correct_answers += 1
        elif any(s in lower for s in partial_signals):
            self.partial_answers += 1

    def note_topic(self, topic_keyword: str):
        """Add a topic to the covered list if not already there."""
        topic_keyword = topic_keyword.strip().lower()
        if topic_keyword and topic_keyword not in [t.lower() for t in self.topics_covered]:
            self.topics_covered.append(topic_keyword.capitalize())

    def score_pct(self) -> int:
        """Calculate score percentage from answered CHECK questions."""
        if self.questions_asked == 0:
            return 0
        score = self.correct_answers + (self.partial_answers * 0.5)
        return int(min(score / self.questions_asked * 100, 100))

# ─── Core Tutor Call ────────────────────────────────────────────────────────

def ask_pybot(session: TutorSession) -> str:
    """Send the full conversation history to Claude and return PyBot's reply."""
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system=PYBOT_SYSTEM,
        messages=session.messages,
    )
    return response.content[0].text

# ─── Display Helpers ────────────────────────────────────────────────────────

def print_pybot(message: str):
    """Print PyBot's response, highlighting CHECK questions."""
    print()
    for line in message.strip().splitlines():
        if line.strip().startswith("CHECK:"):
            print(f"  🔍 {line.strip()}")
        elif line.strip().startswith("```"):
            print(f"  {line}")
        else:
            print(f"  {line}")
    print()

def print_learning_summary(session: TutorSession):
    """Print an encouraging end-of-session summary."""
    score = session.score_pct()

    if score >= 85:
        performance = "Excellent! You've really nailed these concepts."
        medal = "🥇"
    elif score >= 65:
        performance = "Good work! A little more practice and you'll have it solid."
        medal = "🥈"
    elif score >= 40:
        performance = "You're making progress! Review the topics once more and re-run this session."
        medal = "🥉"
    else:
        performance = "Learning takes time — don't give up! Try again tomorrow."
        medal = "💪"

    print(f"\n{'╔' + '═' * 54 + '╗'}")
    print(f"║  🎓 LEARNING SUMMARY — PyBot Session              ║")
    print(f"{'╠' + '═' * 54 + '╣'}")
    print(f"║  Main topic  : {session.main_topic:<38} ║")
    print(f"║  Exchanges   : {session.exchanges:<38} ║")
    print(f"║  CHECK Qs    : {session.questions_asked:<38} ║")
    print(f"║  Correct     : {session.correct_answers:<38} ║")
    print(f"║  Partial     : {session.partial_answers:<38} ║")
    print(f"║  Score       : {str(score) + '%':<38} ║")
    print(f"║  {medal} {performance[:50]:<50} ║")
    print(f"╠{'═' * 54}╣")
    if session.topics_covered:
        print(f"║  Topics covered:                                      ║")
        for topic in session.topics_covered:
            print(f"║    ✅ {topic:<48} ║")
    else:
        print(f"║  Topics covered: (tracked from conversation)          ║")
    print(f"╚{'═' * 54}╝")
    print("\nKeep coding! 🐍")

# ─── Main ───────────────────────────────────────────────────────────────────

print("╔══════════════════════════════════════════════════╗")
print("║  🤖 PYBOT — Your Adaptive Python Tutor           ║")
print("║  Exercise 200 — The Final Boss                   ║")
print("╚══════════════════════════════════════════════════╝\n")

print("PyBot will explain concepts, ask comprehension questions,")
print("and re-explain if you get stuck. Type 'done' to end.\n")

topic = input("📚 What Python topic would you like to learn today? ").strip()
if not topic:
    topic = "Python list comprehensions"
    print(f"(Using default topic: {topic})")

session = TutorSession(topic)
session.note_topic(topic)

# Opening message — student asks to start learning the topic
opening_prompt = (
    f"I want to learn about {topic}. "
    f"Please start with the basics and teach me."
)

print(f"\n{'─' * 54}")
print(f"You: {opening_prompt}\n")

# First exchange
try:
    session.messages.append({"role": "user", "content": opening_prompt})
    reply = ask_pybot(session)
    session.messages.append({"role": "assistant", "content": reply})
    session.exchanges += 1
    if "CHECK:" in reply:
        session.questions_asked += 1

    print("PyBot:")
    print_pybot(reply)

except anthropic.APIError as e:
    print(f"❌ API error: {e}")
    sys.exit(1)

# Ongoing conversation loop
print("─" * 54)
print("Continue the conversation (type 'done' to end, 'topics' to see what we've covered):\n")

while True:
    try:
        user_input = input("You: ").strip()
    except (KeyboardInterrupt, EOFError):
        break

    if not user_input:
        continue

    if user_input.lower() in ("done", "quit", "exit", "bye"):
        break

    # Special command: show covered topics
    if user_input.lower() in ("topics", "what have we covered", "summary"):
        if session.topics_covered:
            print(f"\n  📋 Topics covered so far: {', '.join(session.topics_covered)}\n")
        else:
            print(f"\n  📋 Currently studying: {session.main_topic}\n")
        continue

    # Track any new topic keywords the user mentions
    for keyword in ["function", "class", "loop", "list", "dict", "tuple",
                    "generator", "decorator", "exception", "comprehension",
                    "lambda", "module", "inheritance", "recursion"]:
        if keyword in user_input.lower():
            session.note_topic(keyword)

    # Send to PyBot
    session.messages.append({"role": "user", "content": user_input})

    try:
        reply = ask_pybot(session)
        session.messages.append({"role": "assistant", "content": reply})
        session.exchanges += 1

        # Update metrics based on PyBot's response
        if "CHECK:" in reply:
            session.questions_asked += 1

        positive = ("correct", "exactly", "well done", "you got it", "that's right",
                    "perfect", "great job", "spot on", "excellent")
        partial  = ("almost", "partially", "close", "partly", "nearly")
        lower_reply = reply.lower()

        if any(s in lower_reply for s in positive):
            session.correct_answers += 1
        elif any(s in lower_reply for s in partial):
            session.partial_answers += 1

        print(f"\nPyBot:")
        print_pybot(reply)

    except anthropic.APIError as e:
        print(f"\n  ❌ API error: {e}")
        session.messages.pop()  # remove failed user message

# ─── End of Session ─────────────────────────────────────────────────────────
print_learning_summary(session)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ System prompt engineering — detailed behavioral rules make AI responses consistent
# ✅ Session tracking — a class holding messages + metrics is the backbone of any AI app
# ✅ Multi-turn design — the messages list grows with every exchange; Claude has full context
# ✅ Adaptive behavior — re-explanation on wrong answers is prompt-driven, not code-driven
#
# 🔗 BUILDS ON: ALL of Module 08 — exercises 191–199
# 🚀 NEXT: You've completed Module 08 (AI Lab) and all 200 exercises!
#          You now know Python from print("hello") to building real AI applications.
#          The world is your oyster. 🐍
