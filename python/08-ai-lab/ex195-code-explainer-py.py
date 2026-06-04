# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 195: The Code Explainer
# MODULE: AI Lab | TOPIC: Anthropic SDK, Code Analysis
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
# Your online learning platform helps complete beginners understand Python.
# Any code snippet — no matter how cryptic — gets explained line by line
# in plain English, followed by a one-sentence summary and a complexity
# rating. It's like having a patient teacher on call 24/7.
#
# 🎯 YOUR MISSION:
# 1) Hardcode 4 Python snippets: list comprehension, decorator, generator, class with inheritance
# 2) For each snippet, prompt Claude to explain it line-by-line for a complete beginner
# 3) Ask for a one-sentence summary and a complexity rating 1-10
# 4) Print each snippet + explanation in a clean, readable format
#
# 💡 HINT: Use triple-quoted strings for multi-line code snippets.
#          Include the actual code in the prompt inside backticks so Claude
#          clearly knows what it's looking at.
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

# ─── Code Snippets ──────────────────────────────────────────────────────────

SNIPPETS = [
    {
        "title": "List Comprehension",
        "code": """\
squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(squares)""",
    },
    {
        "title": "Function Decorator",
        "code": """\
import functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper

@timer
def slow_add(a, b):
    import time
    time.sleep(0.1)
    return a + b

print(slow_add(3, 4))""",
    },
    {
        "title": "Generator Function",
        "code": """\
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

gen = fibonacci()
first_ten = [next(gen) for _ in range(10)]
print(first_ten)""",
    },
    {
        "title": "Class with Inheritance",
        "code": """\
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclasses must implement speak()")

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}')"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says: Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"

animals = [Dog("Rex"), Cat("Whiskers"), Dog("Buddy")]
for animal in animals:
    print(animal.speak())""",
    },
]

# ─── Explainer Prompts ──────────────────────────────────────────────────────

EXPLAIN_PROMPT = """You are a patient Python teacher explaining code to a complete beginner.

Explain this Python code line by line. For EACH line (or logical group), say what it does in simple words — no jargon unless you immediately explain it. After the line-by-line breakdown, give a one-sentence summary of what the whole code does.

```python
{code}
```

Format:
LINE-BY-LINE:
[your explanation, one line or group at a time]

SUMMARY: [One sentence: what does this entire code do?]"""

COMPLEXITY_PROMPT = """On a scale from 1 (total beginner) to 10 (Python expert needed), how complex is this code?
Reply in this EXACT format:
COMPLEXITY: [number]
REASON: [one sentence explaining your rating]

```python
{code}
```"""

def explain_code(code: str) -> str:
    """Get a line-by-line explanation from Claude."""
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system="You are a patient, encouraging Python teacher for beginners. Use simple language.",
        messages=[{"role": "user", "content": EXPLAIN_PROMPT.format(code=code)}],
    )
    return message.content[0].text

def rate_complexity(code: str) -> tuple[int, str]:
    """Get a complexity rating 1-10 from Claude."""
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=128,
        messages=[{"role": "user", "content": COMPLEXITY_PROMPT.format(code=code)}],
    )
    raw = message.content[0].text
    complexity = 5
    reason = ""
    for line in raw.splitlines():
        if line.startswith("COMPLEXITY:"):
            try:
                complexity = int(line.split(":", 1)[1].strip())
            except ValueError:
                pass
        elif line.startswith("REASON:"):
            reason = line.split(":", 1)[1].strip()
    return complexity, reason

def complexity_bar(n: int) -> str:
    """Visual complexity bar out of 10."""
    filled = "█" * n
    empty  = "░" * (10 - n)
    return f"{filled}{empty} {n}/10"

def print_explainer_card(snippet: dict, explanation: str, complexity: int, reason: str):
    print(f"\n{'═' * 62}")
    print(f"  📝 {snippet['title']}")
    print(f"{'═' * 62}")
    print(f"\n  SOURCE CODE:")
    for line in snippet["code"].splitlines():
        print(f"    {line}")
    print(f"\n{'─' * 62}")
    print(f"  📖 EXPLANATION:")
    for line in explanation.strip().splitlines():
        # Wrap long lines
        while len(line) > 58:
            print(f"    {line[:58]}")
            line = "      " + line[58:]
        if line.strip():
            print(f"    {line}")
    print(f"\n  🎯 COMPLEXITY: {complexity_bar(complexity)}")
    print(f"     {reason}")
    print(f"{'═' * 62}")

# ─── Main ───────────────────────────────────────────────────────────────────

print("🔍 PYTHON CODE EXPLAINER")
print("Sending 4 code snippets to Claude for beginner-friendly explanations...\n")

for i, snippet in enumerate(SNIPPETS, 1):
    print(f"[{i}/4] Explaining: {snippet['title']}...")
    try:
        explanation = explain_code(snippet["code"])
        complexity, reason = rate_complexity(snippet["code"])
        print_explainer_card(snippet, explanation, complexity, reason)
    except anthropic.APIError as e:
        print(f"  ❌ API error: {e}")

print("\n✅ All snippets explained!")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Code in prompts — wrapping code in triple-backtick blocks helps Claude understand it
# ✅ System prompt for persona — "patient teacher" changes explanation tone and complexity
# ✅ Two separate calls — one for explanation, one for complexity rating (separation of concerns)
# ✅ Complexity ratings — AI can quantify difficulty, which is useful for curriculum tools
#
# 🔗 BUILDS ON: Exercise 193 (structured parsing), Exercise 192 (prompt formatting)
# 🚀 NEXT: Exercise 196 — The Bug Squasher
