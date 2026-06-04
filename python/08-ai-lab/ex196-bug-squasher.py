# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 196: The Bug Squasher
# MODULE: AI Lab | TOPIC: Anthropic SDK, Debugging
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
# Your AI pair programmer never gets tired of reading buggy code.
# Paste in a broken snippet and it comes back with the bug name,
# a plain-English explanation of why it fails, the corrected code,
# and — the really valuable part — a test that would have caught it
# before it shipped to production.
#
# 🎯 YOUR MISSION:
# 1) Hardcode 5 buggy Python snippets covering: off-by-one, type mismatch,
#    logic error (= vs ==), missing return, NameError
# 2) Prompt Claude: "Find the bug. Format: BUG: ... WHY: ... FIX: ..."
# 3) Display BUG, WHY, and FIX sections clearly for each snippet
# 4) Ask Claude to also suggest one test that would catch the bug
#
# 💡 HINT: Ask Claude to put fixed code in a ```python ... ``` block so
#          you can extract it reliably by looking for the backtick fence.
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

# ─── Buggy Snippets ─────────────────────────────────────────────────────────

BUGGY_SNIPPETS = [
    {
        "title": "Off-By-One Error",
        "bug_type": "Off-by-one",
        "code": """\
def get_last_n_items(items, n):
    \"\"\"Return the last n items from a list.\"\"\"
    return items[len(items) - n + 1:]

print(get_last_n_items([1, 2, 3, 4, 5], 3))  # Expected: [3, 4, 5]""",
    },
    {
        "title": "Type Mismatch",
        "bug_type": "Type comparison",
        "code": """\
def is_adult(age):
    \"\"\"Return True if age is 18 or older.\"\"\"
    return age >= "18"

print(is_adult(20))  # Should print True""",
    },
    {
        "title": "Assignment Instead of Comparison",
        "bug_type": "= vs ==",
        "code": """\
def find_target(numbers, target):
    \"\"\"Return True if target is in the list.\"\"\"
    for num in numbers:
        if num == target:
            found = True
    return found

print(find_target([1, 2, 3], 5))  # Should print False""",
    },
    {
        "title": "Missing Return",
        "bug_type": "Missing return statement",
        "code": """\
def celsius_to_fahrenheit(c):
    \"\"\"Convert Celsius to Fahrenheit.\"\"\"
    result = (c * 9 / 5) + 32

temp = celsius_to_fahrenheit(100)
print(f"100°C = {temp}°F")  # Should print 212.0""",
    },
    {
        "title": "NameError — Undefined Variable",
        "bug_type": "NameError",
        "code": """\
def calculate_bmi(weight_kg, height_m):
    \"\"\"Calculate Body Mass Index.\"\"\"
    bmi = weight / height_m ** 2
    return round(bmi, 1)

print(calculate_bmi(70, 1.75))  # Should print 22.9""",
    },
]

# ─── Debug Prompt ───────────────────────────────────────────────────────────

DEBUG_PROMPT = """You are an expert Python debugger. Find the bug in this code.

```python
{code}
```

Reply in this EXACT format:

BUG: [Short name/type of the bug]
WHY: [Plain English explanation of why this code fails]
FIX:
```python
[Complete corrected version of the code]
```
TEST: [One assert statement that would catch this bug, e.g.: assert get_last_n_items([1,2,3,4,5], 3) == [3,4,5]]"""

def squash_bug(snippet: dict) -> dict:
    """Send buggy code to Claude and parse the structured response."""
    prompt = DEBUG_PROMPT.format(code=snippet["code"])
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=768,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = message.content[0].text
    return parse_debug_response(raw)

def parse_debug_response(raw: str) -> dict:
    """Parse the structured BUG/WHY/FIX/TEST response."""
    result = {"bug": "", "why": "", "fix": "", "test": "", "raw": raw}

    lines = raw.splitlines()
    current_section = None
    fix_lines = []
    in_code_block = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("BUG:"):
            current_section = "bug"
            result["bug"] = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("WHY:"):
            current_section = "why"
            result["why"] = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("FIX:"):
            current_section = "fix"
        elif stripped.startswith("TEST:"):
            current_section = "test"
            result["test"] = stripped.split(":", 1)[1].strip()
            in_code_block = False
        elif current_section == "fix":
            if stripped == "```python":
                in_code_block = True
            elif stripped == "```":
                in_code_block = False
            elif in_code_block:
                fix_lines.append(line)
            elif current_section == "why" and stripped:
                result["why"] += " " + stripped
        elif current_section == "why" and stripped and not stripped.startswith("FIX"):
            if not stripped.startswith("```") and not stripped.startswith("TEST"):
                result["why"] += " " + stripped

    result["fix"] = "\n".join(fix_lines).strip()
    return result

def print_debug_card(snippet: dict, result: dict):
    print(f"\n{'═' * 62}")
    print(f"  🐛 BUG #{BUGGY_SNIPPETS.index(snippet) + 1}: {snippet['title']}")
    print(f"{'═' * 62}")

    print(f"\n  BROKEN CODE:")
    for line in snippet["code"].splitlines():
        print(f"    {line}")

    print(f"\n  {'─' * 58}")
    print(f"  🔍 BUG IDENTIFIED: {result['bug'] or '(see raw below)'}")
    print(f"\n  ❓ WHY IT FAILS:")
    why = result['why'] or result['raw'].split('\n')[1] if result['raw'] else '(see raw)'
    while len(why) > 58:
        print(f"    {why[:58]}")
        why = "    " + why[58:]
    print(f"    {why}")

    if result["fix"]:
        print(f"\n  ✅ CORRECTED CODE:")
        for line in result["fix"].splitlines():
            print(f"    {line}")

    if result["test"]:
        print(f"\n  🧪 CATCHING TEST:")
        print(f"    {result['test']}")

    print(f"{'═' * 62}")

# ─── Main ───────────────────────────────────────────────────────────────────

print("🐛 BUG SQUASHER — AI-Powered Python Debugger")
print(f"Analyzing {len(BUGGY_SNIPPETS)} buggy code snippets...\n")

for snippet in BUGGY_SNIPPETS:
    print(f"⏳ Analyzing: {snippet['title']} ({snippet['bug_type']})...")
    try:
        result = squash_bug(snippet)
        print_debug_card(snippet, result)
    except anthropic.APIError as e:
        print(f"  ❌ API error: {e}")

print(f"\n✅ All {len(BUGGY_SNIPPETS)} bugs squashed!")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Debugging prompts — asking for BUG + WHY + FIX + TEST covers all bases
# ✅ Code fence extraction — parsing ```python ... ``` blocks from AI output
# ✅ Structured multi-section parsing — tracking which section you're in while reading lines
# ✅ Test generation — Claude can write assert statements that prove the fix works
#
# 🔗 BUILDS ON: Exercise 195 (code in prompts), Exercise 193 (multi-field parsing)
# 🚀 NEXT: Exercise 197 — The Study Buddy
