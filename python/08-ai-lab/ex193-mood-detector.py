# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 193: The Mood Detector
# MODULE: AI Lab | TOPIC: Anthropic SDK, Structured Response Parsing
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
# Your sentiment service needs more nuance than positive/negative.
# A customer review might be "satisfied but cautious" — and knowing
# that the word "cautious" drove the emotion is more valuable than a
# +1/-1 score. Claude identifies the specific emotion, confidence,
# and the exact phrases that signal it.
#
# 🎯 YOUR MISSION:
# 1) Hardcode 4 sample texts with clearly different emotions
# 2) Prompt Claude: "Analyze emotion. Reply in EXACT format:\nEMOTION: ...\nCONFIDENCE: 0-100\nCUES: ...\nEXPLANATION: ..."
# 3) Parse the response — split on newlines, extract each field by its label
# 4) Display a formatted emotion card for each text
#
# 💡 HINT: Parse each line with line.split(":", 1)[1].strip() — the maxsplit=1
#          prevents splitting on colons that appear inside the value.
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

# ─── Sample Texts ───────────────────────────────────────────────────────────

SAMPLES = [
    {
        "label": "Product Review",
        "text": "I've been using this coffee maker for three months and honestly, "
                "I can't imagine starting my morning without it. Every cup comes out "
                "perfect. I even bought one for my parents. Best purchase I've made this year!",
    },
    {
        "label": "Support Ticket",
        "text": "I've sent four emails over two weeks and nobody has responded. "
                "The product stopped working on day three and now I'm stuck with a "
                "useless piece of hardware. This is absolutely unacceptable.",
    },
    {
        "label": "Work Email",
        "text": "I noticed the Q3 numbers came in slightly below forecast again. "
                "I'm not panicking yet, but I think we need to have a serious conversation "
                "about the pipeline before the board meeting. Can we find time this week?",
    },
    {
        "label": "Social Media Post",
        "text": "Just found out I got into my first-choice grad school!! "
                "I literally cannot stop shaking. Four years of work and it finally paid off. "
                "I have no idea what to do with myself right now 😭🎉",
    },
]

# ─── Emotion Prompt ─────────────────────────────────────────────────────────

EMOTION_PROMPT = """Analyze the primary emotion expressed in the following text.
Reply in this EXACT format (no extra text before or after):

EMOTION: [single emotion word, e.g. joy, frustration, anxiety, excitement]
CONFIDENCE: [integer 0-100]
CUES: [comma-separated short phrases from the text that signal the emotion]
EXPLANATION: [one sentence explaining why this is the dominant emotion]

Text to analyze:
{text}"""

def detect_mood(text: str) -> dict:
    """Ask Claude to analyze emotion and parse the structured response."""
    prompt = EMOTION_PROMPT.format(text=text)
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=256,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = message.content[0].text

    # Parse the structured response
    result = {"emotion": "unknown", "confidence": 0, "cues": [], "explanation": "", "raw": raw}
    for line in raw.strip().splitlines():
        line = line.strip()
        if line.startswith("EMOTION:"):
            result["emotion"] = line.split(":", 1)[1].strip()
        elif line.startswith("CONFIDENCE:"):
            try:
                result["confidence"] = int(line.split(":", 1)[1].strip())
            except ValueError:
                result["confidence"] = 0
        elif line.startswith("CUES:"):
            cues_str = line.split(":", 1)[1].strip()
            result["cues"] = [c.strip() for c in cues_str.split(",")]
        elif line.startswith("EXPLANATION:"):
            result["explanation"] = line.split(":", 1)[1].strip()
    return result

def emotion_emoji(emotion: str) -> str:
    mapping = {
        "joy": "😄", "happiness": "😄", "excitement": "🤩", "delight": "😊",
        "frustration": "😤", "anger": "😠", "rage": "🤬",
        "anxiety": "😰", "worry": "😟", "concern": "😕",
        "sadness": "😢", "grief": "😭",
        "satisfaction": "😌", "contentment": "😌",
        "fear": "😨", "surprise": "😲",
    }
    return mapping.get(emotion.lower(), "🤔")

def confidence_bar(confidence: int, width: int = 20) -> str:
    filled = int(confidence / 100 * width)
    return "█" * filled + "░" * (width - filled)

def print_emotion_card(sample: dict, result: dict):
    emotion = result["emotion"].upper()
    emoji   = emotion_emoji(result["emotion"])
    conf    = result["confidence"]
    bar     = confidence_bar(conf)

    print(f"\n┌─────────────────────────────────────────────────┐")
    print(f"│  {emoji}  {sample['label']:<44}│")
    print(f"├─────────────────────────────────────────────────┤")
    print(f"│  EMOTION    : {emotion:<36}│")
    print(f"│  CONFIDENCE : {bar} {conf:>3}%     │")
    print(f"│  CUES       :                                   │")
    for cue in result["cues"][:3]:
        print(f"│    → \"{cue[:43]}\" │"[:52] + "│")
    print(f"│  EXPLANATION:                                   │")
    # Word-wrap explanation to 47 chars
    explanation = result["explanation"]
    while explanation:
        chunk, explanation = explanation[:47], explanation[47:]
        print(f"│    {chunk:<47}│")
    print(f"│  TEXT PREVIEW: \"{sample['text'][:35]}...\"  │")
    print(f"└─────────────────────────────────────────────────┘")

# ─── Main ───────────────────────────────────────────────────────────────────

print("🎭 MOOD DETECTOR")
print("Analyzing emotions in 4 sample texts...\n")

for sample in SAMPLES:
    print(f"⏳ Analyzing: {sample['label']}...")
    try:
        result = detect_mood(sample["text"])
        print_emotion_card(sample, result)
    except anthropic.APIError as e:
        print(f"❌ API error: {e}")

print("\n✅ Emotion analysis complete.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Structured response parsing — line.split(":", 1)[1] extracts values reliably
# ✅ maxsplit=1 — critical when values themselves contain colons
# ✅ Emotion analysis prompt — asking for EMOTION, CONFIDENCE, CUES, EXPLANATION together
# ✅ Confidence scores — Claude can express uncertainty as a number you can act on
#
# 🔗 BUILDS ON: Exercise 192 (structured prompts and output parsing)
# 🚀 NEXT: Exercise 194 — The Recipe Creator
