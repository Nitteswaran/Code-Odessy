# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 141: The Greeting Factory
# MODULE: Function Factory | TOPIC: Functions, Default Arguments, *args, **kwargs
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your customer service platform serves 40 countries. The greeting
# system must be flexible enough to say "Hello, Maria!" in English,
# "Hola, Carlos!" in Spanish, or a custom greeting with no name at all.
# One function, every combination, zero crashes.
#
# 🎯 YOUR MISSION:
# 1) greet(name="Guest", greeting="Hello", punctuation="!") — defaults for all
# 2) greet() with no args should work fine
# 3) greet_many(*names) — greet any number of names
# 4) custom_greet(**options) — build greeting from keyword options
# 5) Test every combination
#
# 💡 HINT: *args collects positional arguments as a tuple.
#    **kwargs collects keyword arguments as a dictionary.
#    Real engineers look things up — that's not cheating.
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

# 1) Standard function with default arguments
def greet(name="Guest", greeting="Hello", punctuation="!"):
    """Greet a single person with configurable options."""
    return f"{greeting}, {name}{punctuation}"

# 2) *args version — greet any number of names
def greet_many(*names, greeting="Hello"):
    """Greet multiple people at once."""
    if not names:
        return f"{greeting}, everyone!"
    return "\n".join(f"  {greeting}, {name}!" for name in names)

# 3) **kwargs version — fully customisable via keyword arguments
def custom_greet(**options):
    """Build a greeting from any combination of keyword options.

    Recognized keys: greeting, name, punctuation, title, language
    """
    greeting    = options.get("greeting", "Hello")
    name        = options.get("name", "Guest")
    punctuation = options.get("punctuation", "!")
    title       = options.get("title", "")
    language    = options.get("language", "en")

    lang_note = f" [{language.upper()}]" if language != "en" else ""
    full_name  = f"{title} {name}".strip() if title else name
    return f"{greeting}, {full_name}{punctuation}{lang_note}"

# ── Tests ─────────────────────────────────────────────
print("=" * 52)
print("   👋  GREETING FACTORY — All Combinations")
print("=" * 52)

print("\n  ── greet() — default arguments ────────────")
print(" ", greet())                                # all defaults
print(" ", greet("Alice"))                         # custom name
print(" ", greet("Carlos", "Hola"))               # name + greeting
print(" ", greet("Maria", "Ciao", "~"))           # all three

print("\n  ── greet_many() — *args ────────────────────")
print(greet_many())                               # no names
print(greet_many("Bob", "Diana", "Eve"))
print(greet_many("Liam", "Noah", greeting="Hey"))

print("\n  ── custom_greet() — **kwargs ────────────────")
print(" ", custom_greet())
print(" ", custom_greet(name="Dr. Wong", title="Dr.", greeting="Good morning", punctuation="."))
print(" ", custom_greet(name="Elena", greeting="Hola", language="es"))
print(" ", custom_greet(name="Yuki", greeting="Konnichiwa", language="ja", punctuation=" 🎌"))

print("=" * 52)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Default arguments — provide fallback values so callers can omit parameters
# ✅ *args — collects any number of positional arguments into a tuple
# ✅ **kwargs — collects any number of keyword arguments into a dictionary
# ✅ .get(key, default) — safely reads from a dict with a fallback value
#
# 🔗 BUILDS ON: Exercise 140 — Control flow mastery
# 🚀 NEXT: Exercise 142 — The Stats Reporter
