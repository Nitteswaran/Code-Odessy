# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 147: The Unpacker
# MODULE: Function Factory | TOPIC: *args, **kwargs, Unpacking Operators
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the flexible API interface for a reporting tool.
# Sometimes the caller knows exactly how many arguments they'll send.
# Sometimes they don't. The * and ** operators let you write functions
# that gracefully handle both — and let callers unpack data structures
# directly into function calls without any ceremony.
#
# 🎯 YOUR MISSION:
# 1) Use *args to accept any number of numbers; return sum, avg, min, max
# 2) Use **kwargs to build a formatted profile string from any fields
# 3) Unpack a list into a function call: func(*my_list)
# 4) Merge two dicts using {**dict1, **dict2}
#
# 💡 HINT: *args is a tuple inside the function; **kwargs is a dict.
#    my_func(*[1,2,3]) is the same as my_func(1, 2, 3).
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

# 1) *args: flexible number stats
def number_stats(*args):
    """Accept any number of numeric arguments and return statistics."""
    if not args:
        return {"error": "No numbers provided"}
    return {
        "count"  : len(args),
        "sum"    : sum(args),
        "average": sum(args) / len(args),
        "min"    : min(args),
        "max"    : max(args),
    }

# 2) **kwargs: profile builder
def build_profile(**kwargs):
    """Build a formatted profile string from any keyword fields."""
    lines = ["  ┌─────────────────────────────────"]
    lines.append("  │  PROFILE")
    lines.append("  ├─────────────────────────────────")
    for key, value in kwargs.items():
        label = key.replace("_", " ").title()
        lines.append(f"  │  {label:<16}: {value}")
    lines.append("  └─────────────────────────────────")
    return "\n".join(lines)

# 3) A plain function to demonstrate unpacking
def add_three(a, b, c):
    return a + b + c

print("=" * 50)
print("   📦  THE UNPACKER — Packing & Unpacking")
print("=" * 50)

# Test *args
print("\n  ── *args: number_stats() ───────────────────")
for nums in [(5,), (1, 2, 3), (10, 20, 30, 40, 50)]:
    stats = number_stats(*nums)
    print(f"  Input {nums}:")
    for k, v in stats.items():
        print(f"    {k:<10}: {v}")

# Test **kwargs
print("\n  ── **kwargs: build_profile() ───────────────")
profile = build_profile(
    name="Jordan Blake",
    role="Senior Developer",
    team="Platform",
    years_exp=7,
    location="Remote"
)
print(profile)

# Test list unpacking into function call
print("\n  ── Unpack list into function (*list) ────────")
coords = [3, 14, 7]
result = add_three(*coords)
print(f"  add_three(*{coords}) → {result}")

# Demonstrate **dict unpacking call
def describe(color, size, material):
    return f"A {size} {color} {material} chair"

chair_specs = {"color": "red", "size": "large", "material": "oak"}
print(f"\n  describe(**{chair_specs})")
print(f"  → '{describe(**chair_specs)}'")

# Merge two dicts
print("\n  ── Merge two dicts: {{**d1, **d2}} ─────────")
defaults  = {"theme": "dark", "lang": "en", "timeout": 30}
overrides = {"lang": "fr", "timeout": 60, "debug": True}
merged    = {**defaults, **overrides}
print(f"  defaults  : {defaults}")
print(f"  overrides : {overrides}")
print(f"  merged    : {merged}")

print("=" * 50)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ *args — collects unlimited positional arguments into a tuple
# ✅ **kwargs — collects unlimited keyword arguments into a dictionary
# ✅ *list unpacking — pass a list as individual positional arguments
# ✅ {**d1, **d2} — merge two dicts; later dict's keys override earlier ones
#
# 🔗 BUILDS ON: Exercise 146 — generators and lazy evaluation
# 🚀 NEXT: Exercise 148 — The Inner Sanctum
