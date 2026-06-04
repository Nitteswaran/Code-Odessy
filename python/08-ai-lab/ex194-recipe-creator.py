# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 194: The Recipe Creator
# MODULE: AI Lab | TOPIC: Anthropic SDK, Creative Prompting, User Input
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
# Your AI cooking assistant invents unique recipes from whatever's lurking
# in your fridge. Peanut butter, pickles, and leftover rice? Challenge
# accepted. The stranger the ingredients, the more creative Claude gets —
# and the output is always a proper recipe card with measurements,
# instructions, and a name that would make a Michelin inspector weep.
#
# 🎯 YOUR MISSION:
# 1) Ask the user to enter 3-5 ingredients separated by commas
# 2) Build a creative prompt asking Claude to invent a recipe using ONLY those ingredients
# 3) Request: creative name, difficulty, prep time, ingredients with measurements,
#    numbered cooking instructions
# 4) Display the recipe as a formatted card in the terminal
# 5) Ask: "Save to recipe.txt?" — if yes, write the recipe to a file
#
# 💡 HINT: Put the ingredients into your prompt with ", ".join(ingredients_list).
#          The more specific your format instructions, the better the output.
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

RECIPE_PROMPT = """You are a creative chef who can make any ingredient combination sound delicious.
Create a unique recipe using ONLY these ingredients: {ingredients}

Format your response EXACTLY like this:

RECIPE NAME: [Creative, evocative name — be inventive]
DIFFICULTY: [Easy / Medium / Hard]
PREP TIME: [X minutes]
COOK TIME: [X minutes]
SERVES: [number]

INGREDIENTS:
• [ingredient] — [specific measurement]
• [ingredient] — [specific measurement]
[continue for all ingredients]

INSTRUCTIONS:
1. [Clear, specific step]
2. [Clear, specific step]
3. [Continue until complete]

CHEF'S NOTE: [One sentence tip that makes this dish special]

Make it sound genuinely appetizing even if the combination is unusual."""

def create_recipe(ingredients: list[str]) -> str:
    """Ask Claude to invent a recipe from the given ingredients."""
    ingredient_str = ", ".join(ingredients)
    prompt = RECIPE_PROMPT.format(ingredients=ingredient_str)
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text

def print_recipe_card(recipe: str, ingredients: list[str]):
    """Display the recipe in a formatted terminal card."""
    width = 60
    print(f"\n{'╔' + '═' * (width - 2) + '╗'}")
    print(f"║{'🍳  AI RECIPE CREATOR':^{width - 2}}║")
    print(f"║{'Ingredients: ' + ', '.join(ingredients):^{width - 2}}║")
    print(f"{'╠' + '═' * (width - 2) + '╣'}")

    for line in recipe.strip().splitlines():
        # Highlight section headers
        if any(line.startswith(h) for h in
               ("RECIPE NAME:", "DIFFICULTY:", "PREP TIME:", "COOK TIME:", "SERVES:")):
            print(f"║  {'✨ ' + line:<{width - 5}}   ║")
        elif line in ("INGREDIENTS:", "INSTRUCTIONS:") or line.startswith("CHEF'S NOTE:"):
            print(f"{'╠' + '─' * (width - 2) + '╣'}")
            print(f"║  {line:<{width - 4}}  ║")
        elif line.strip():
            # Wrap long lines
            while len(line) > width - 4:
                print(f"║  {line[:width - 4]}  ║")
                line = "    " + line[width - 4:]
            print(f"║  {line:<{width - 4}}  ║")

    print(f"{'╚' + '═' * (width - 2) + '╝'}")

def save_recipe(recipe: str, ingredients: list[str]):
    """Save recipe to a .txt file."""
    filename = "recipe_" + "_".join(ingredients[:2]).replace(" ", "_") + ".txt"
    with open(filename, "w") as f:
        f.write(f"Ingredients: {', '.join(ingredients)}\n")
        f.write("=" * 50 + "\n\n")
        f.write(recipe)
    print(f"\n💾 Recipe saved to: {filename}")

# ─── Main ───────────────────────────────────────────────────────────────────

print("🍳 AI RECIPE CREATOR")
print("Enter your ingredients and Claude will invent something delicious.\n")

raw = input("Enter 3-5 ingredients (comma-separated): ").strip()
if not raw:
    raw = "peanut butter, pickles, ramen noodles, sriracha"
    print(f"(Using demo ingredients: {raw})")

ingredients = [i.strip() for i in raw.split(",") if i.strip()]

if len(ingredients) < 2:
    print("❌ Please enter at least 2 ingredients.")
    sys.exit(1)

print(f"\n✅ Got {len(ingredients)} ingredients: {', '.join(ingredients)}")
print("⏳ Creating recipe...\n")

try:
    recipe = create_recipe(ingredients)
    print_recipe_card(recipe, ingredients)

    save = input("\nSave recipe to file? (y/n): ").strip().lower()
    if save == "y":
        save_recipe(recipe, ingredients)

except anthropic.APIError as e:
    print(f"❌ API error: {e}")
    sys.exit(1)

print("\n✅ Bon appétit!")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Creative prompting — "be inventive", "make it sound appetizing" changes tone dramatically
# ✅ Format specification — asking for exact headers makes output easy to display
# ✅ User input flow — collect → validate → prompt → display → optional file save
# ✅ File saving — writing Claude's output to disk for later use
#
# 🔗 BUILDS ON: Exercise 192 (structured prompts), Exercise 193 (parsing output)
# 🚀 NEXT: Exercise 195 — The Code Explainer
