# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 191: The Python Butler
# MODULE: AI Lab | TOPIC: Anthropic SDK, Conversation Loop, Message History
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
# Your first real AI application — a terminal chatbot named Alfred who
# remembers everything you've said this session. Unlike a simple one-shot
# prompt, Alfred's conversation history grows with every exchange, so he
# can refer back to what you said three messages ago like a proper butler.
#
# 🎯 YOUR MISSION:
# 1) client = anthropic.Anthropic()  — reads ANTHROPIC_API_KEY from env
# 2) messages = []  — this list stores the full conversation history
# 3) System prompt: "You are Alfred, a witty and sophisticated butler with dry humor."
# 4) while True loop: user types a message with input()
# 5) Append user message dict, call API with full messages list, print response
# 6) Append assistant response to history so Alfred remembers it
# 7) Type "exit" to quit — print a conversation summary (total exchanges)
#
# 💡 HINT: Messages list format: [{"role": "user", "content": "..."},
#          {"role": "assistant", "content": "..."}]. Both sides must alternate.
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
    """Exit gracefully if no API key is set."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY not set.")
        print("   Run: export ANTHROPIC_API_KEY='your-key-here'")
        print("   Get a free key at: https://console.anthropic.com")
        sys.exit(1)

check_api_key()

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

SYSTEM_PROMPT = (
    "You are Alfred, a witty and sophisticated butler with dry humor. "
    "You are impeccably polite but occasionally let a dry, deadpan observation "
    "slip through. You address the user as 'sir' or 'madam' and take great pride "
    "in your encyclopedic knowledge. Keep responses concise — no more than 3 sentences "
    "unless the user asks for more detail."
)

def ask_alfred(messages: list) -> str:
    """Send the conversation history to Claude and get Alfred's reply."""
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    return response.content[0].text

# ─── Main Conversation Loop ──────────────────────────────────────────────────

print("┌─────────────────────────────────────────────┐")
print("│  🎩 ALFRED — Your Personal Python Butler    │")
print("│  Type 'exit' to end the session.            │")
print("└─────────────────────────────────────────────┘\n")

messages = []       # full conversation history
exchange_count = 0

while True:
    try:
        user_input = input("You: ").strip()
    except (KeyboardInterrupt, EOFError):
        user_input = "exit"

    if not user_input:
        continue

    if user_input.lower() in ("exit", "quit", "bye"):
        break

    # Append user's message to history
    messages.append({"role": "user", "content": user_input})

    # Call the API with the full conversation so far
    try:
        reply = ask_alfred(messages)
    except anthropic.APIConnectionError:
        print("Alfred: I'm afraid my communication line appears to be down, sir.")
        messages.pop()  # remove the failed user message to keep history clean
        continue
    except anthropic.APIStatusError as e:
        print(f"Alfred: A most unfortunate error has occurred: {e.status_code}.")
        messages.pop()
        continue

    # Append Alfred's response to history
    messages.append({"role": "assistant", "content": reply})
    exchange_count += 1

    print(f"\nAlfred: {reply}\n")

# ─── Goodbye Summary ────────────────────────────────────────────────────────
print("\n┌─────────────────────────────────────────────┐")
print("│  🎩 Session Summary                         │")
print(f"│  Exchanges : {exchange_count:<32}│")
print(f"│  History   : {len(messages):<2} messages stored           │")
print("│  Alfred bids you a most pleasant farewell.  │")
print("└─────────────────────────────────────────────┘")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ anthropic.Anthropic() — the SDK client; reads ANTHROPIC_API_KEY automatically
# ✅ messages list — growing array of {"role", "content"} dicts; this IS the memory
# ✅ system= parameter — sets Alfred's personality without appearing in messages list
# ✅ Appending both sides — you must add both user AND assistant turns to maintain context
#
# 🔗 BUILDS ON: Module 07 (requests/API calls), Python loops, lists
# 🚀 NEXT: Exercise 192 — The Summarizer
