# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 199: The Data Analyst
# MODULE: AI Lab | TOPIC: Anthropic SDK, Data Interpretation, Conversation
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
# Your AI analyst reads raw CSV data and surfaces insights a busy manager
# would miss in a spreadsheet. But the real power is in the follow-up:
# "Why did the West region underperform?" "What would happen if we doubled
# the top product?" Each follow-up builds on the last, and Claude
# remembers the full conversation.
#
# 🎯 YOUR MISSION:
# 1) Hardcode sample sales CSV (10 rows, 5 columns: date, product, region, units, revenue)
# 2) Initial analysis prompt: top performer, worst performer, key trend, anomaly, 3 recommendations
# 3) Display the formatted analysis
# 4) Follow-up questions loop (up to 5 exchanges) with full conversation history
# 5) Show how the context grows: print len(messages) after each exchange
#
# 💡 HINT: Include the CSV data in the FIRST user message. Then subsequent messages
#          are follow-up questions only — Claude remembers the data from turn 1.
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

# ─── Sample Sales Data ──────────────────────────────────────────────────────

SALES_CSV = """date,product,region,units,revenue
2025-01-05,Widget Pro,North,142,7100
2025-01-12,Widget Lite,South,89,2670
2025-01-19,Gadget X,West,203,20300
2025-01-26,Widget Pro,East,55,2750
2025-02-02,Gadget X,North,310,31000
2025-02-09,Widget Lite,West,12,360
2025-02-16,Widget Pro,South,198,9900
2025-02-23,Gadget X,East,87,8700
2025-03-01,Widget Lite,North,445,13350
2025-03-08,Widget Pro,West,33,1650"""

INITIAL_ANALYSIS_PROMPT = f"""Here is our Q1 2025 sales data in CSV format:

{SALES_CSV}

Please analyze this data and provide:
1. TOP PERFORMER: Which product/region combination generated the most revenue?
2. WORST PERFORMER: Which combination had the lowest revenue and why might that be?
3. KEY TREND: What is the most notable trend across the data?
4. ANOMALY: Is there any data point that looks unusual or surprising?
5. RECOMMENDATIONS: Give three specific, actionable recommendations based on this data.

Format each section with its number and label clearly."""

SYSTEM_PROMPT = """You are a sharp, concise data analyst. You analyze sales data with precision
and offer clear, actionable business insights. When answering follow-up questions,
reference specific numbers from the data to support your points."""

def call_claude(messages: list) -> str:
    """Send the conversation to Claude and return the reply."""
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    return response.content[0].text

def print_analysis(analysis: str):
    """Print the initial analysis with section highlights."""
    print(f"\n{'═' * 62}")
    print(f"  📊 AI SALES ANALYSIS — Q1 2025")
    print(f"{'═' * 62}")
    for line in analysis.strip().splitlines():
        # Highlight numbered section headers
        stripped = line.strip()
        if stripped and stripped[0].isdigit() and ". " in stripped[:4]:
            print(f"\n  {line}")
        elif line.strip():
            print(f"  {line}")
    print(f"\n{'═' * 62}")

def print_data_preview():
    """Print a quick summary of the CSV data."""
    rows = [r.split(",") for r in SALES_CSV.strip().splitlines()]
    headers = rows[0]
    data    = rows[1:]

    print(f"\n📋 DATA LOADED: {len(data)} rows × {len(headers)} columns")
    print(f"   Columns: {', '.join(headers)}")
    print(f"   Date range: {data[0][0]} → {data[-1][0]}")

    total_revenue = sum(float(r[4]) for r in data)
    total_units   = sum(int(r[3]) for r in data)
    print(f"   Total revenue: ${total_revenue:,.0f}  |  Total units: {total_units:,}")

# ─── Main ───────────────────────────────────────────────────────────────────

print("📈 AI DATA ANALYST")
print("=" * 62)

print_data_preview()
print("\n⏳ Running initial analysis...")

messages = []

# Turn 1: Initial analysis with the full CSV
messages.append({"role": "user", "content": INITIAL_ANALYSIS_PROMPT})

try:
    analysis = call_claude(messages)
    messages.append({"role": "assistant", "content": analysis})
    print_analysis(analysis)
    print(f"\n  📦 Context size: {len(messages)} messages\n")

except anthropic.APIError as e:
    print(f"❌ API error: {e}")
    sys.exit(1)

# Turns 2-6: Follow-up questions
print("💬 Follow-up mode — ask anything about the data.")
print("   Example questions:")
print("   - Why do you think Widget Lite performed so poorly in the West?")
print("   - What's the average revenue per unit for each product?")
print("   - If we doubled Gadget X sales in the East, what would total revenue be?")
print("   - Which region should we prioritize for next quarter?")
print("   - What's the revenue split by region as percentages?")
print("\n   Type 'done' to end the session.\n")

max_followups = 5
followup_count = 0

while followup_count < max_followups:
    remaining = max_followups - followup_count
    try:
        question = input(f"❓ Follow-up ({remaining} remaining): ").strip()
    except (KeyboardInterrupt, EOFError):
        break

    if not question:
        continue

    if question.lower() in ("done", "quit", "exit"):
        break

    messages.append({"role": "user", "content": question})
    print("  ⏳ Analyzing...")

    try:
        answer = call_claude(messages)
        messages.append({"role": "assistant", "content": answer})
        followup_count += 1

        print(f"\n  🤖 {answer}\n")
        print(f"  📦 Context size: {len(messages)} messages "
              f"(~{sum(len(m['content']) for m in messages)} chars)\n")

    except anthropic.APIError as e:
        print(f"  ❌ API error: {e}")
        messages.pop()  # remove failed user message

# ─── Session Summary ────────────────────────────────────────────────────────
print(f"\n{'═' * 62}")
print(f"  📊 SESSION SUMMARY")
print(f"{'═' * 62}")
print(f"  Total conversation turns : {len(messages)}")
print(f"  Follow-up questions      : {followup_count}")
print(f"  Final context size       : ~{sum(len(m['content']) for m in messages):,} chars")
print(f"\n  💡 Key insight: the conversation history IS the 'memory'.")
print(f"     Claude knew about the CSV data in every follow-up because")
print(f"     we included all {len(messages)} messages in every API call.")
print(f"{'═' * 62}")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Data in prompts — pasting CSV directly into the first message works for small datasets
# ✅ Context accumulation — messages list grows; Claude sees full history every call
# ✅ Multi-turn data analysis — follow-ups reference prior analysis; no data repetition needed
# ✅ Context size awareness — tracking total chars prepares you for token limit management
#
# 🔗 BUILDS ON: Exercise 191 (message history), Exercise 198 (document grounding)
# 🚀 NEXT: Exercise 200 — The Multi-Turn Tutor (Final Boss!)
