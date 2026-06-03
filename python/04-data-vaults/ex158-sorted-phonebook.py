# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 158: The Sorted Phonebook
# MODULE: Data Vaults | TOPIC: Dict Sorting, .items(), Grouping
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# A contact directory app stores names and phone numbers in a dict.
# Users want alphabetical listings, partial-name search, area-code
# sorting, and a grouped A–Z directory view — all without changing
# the underlying data structure.
#
# 🎯 YOUR MISSION:
# 1) Dict of 10 contacts {name: phone}
# 2) Sort by name: sorted(phonebook.items())
# 3) Sort by phone area code
# 4) Search: find_contacts(partial_name) returns matches (case-insensitive)
# 5) Print formatted directory with column alignment
# 6) Group by first letter: print A section, B section, etc.
#
# 💡 HINT: sorted(d.items(), key=lambda kv: kv[1][:3]) sorts by the first 3 chars of the value.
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
from itertools import groupby

# ── 1: Phonebook dict ─────────────────────────────────
phonebook = {
    "Alice Chen":       "415-555-0192",
    "Bob Martinez":     "212-555-0847",
    "Carol Nguyen":     "415-555-0341",
    "Dave Okafor":      "718-555-0256",
    "Eve Petrov":       "212-555-0963",
    "Frank Schultz":    "303-555-0712",
    "Grace Kim":        "415-555-0588",
    "Hank Williams":    "718-555-0134",
    "Irene Tanaka":     "303-555-0445",
    "Jack O'Brien":     "212-555-0079",
}


# ── 2: Sort by name ───────────────────────────────────
def sorted_by_name(pb):
    return sorted(pb.items(), key=lambda kv: kv[0].lower())


# ── 3: Sort by area code ─────────────────────────────
def sorted_by_area(pb):
    return sorted(pb.items(), key=lambda kv: kv[1][:3])


# ── 4: Partial name search ────────────────────────────
def find_contacts(pb, partial_name):
    """Case-insensitive search — matches anywhere in the name."""
    query = partial_name.lower()
    return [(name, phone) for name, phone in pb.items()
            if query in name.lower()]


# ── 5: Formatted directory ────────────────────────────
def print_directory(entries, title="PHONE DIRECTORY"):
    name_w  = max(len(name) for name, _ in entries) + 2
    phone_w = 14
    width   = name_w + phone_w + 4

    print("\n" + "═" * width)
    print(f"{title:^{width}}")
    print("═" * width)
    for name, phone in entries:
        dots = "." * (name_w - len(name))
        print(f"  {name}{dots} {phone}")
    print("═" * width)


# ── 6: Group by first letter ──────────────────────────
def print_grouped_directory(pb):
    sorted_entries = sorted_by_name(pb)
    print("\n" + "═" * 38)
    print(f"{'A–Z DIRECTORY':^38}")
    print("═" * 38)
    for letter, group in groupby(sorted_entries, key=lambda kv: kv[0][0].upper()):
        print(f"\n  ── {letter} ──")
        for name, phone in group:
            print(f"    {name:<22} {phone}")
    print()


# ── Demo ──────────────────────────────────────────────
print_directory(sorted_by_name(phonebook), "ALPHABETICAL DIRECTORY")
print_directory(sorted_by_area(phonebook), "SORTED BY AREA CODE")

print("\n=== Search: 'an' ===")
results = find_contacts(phonebook, "an")
if results:
    for name, phone in results:
        print(f"  {name:<22} {phone}")
else:
    print("  No matches found.")

print("\n=== Search: '415' ===")
results = find_contacts(phonebook, "415")
for name, phone in results:
    print(f"  {name:<22} {phone}")

print("\n=== Search: 'xyz' (no match) ===")
results = find_contacts(phonebook, "xyz")
print(f"  Found: {len(results)} result(s)")

print_grouped_directory(phonebook)

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ dict.items() — returns (key, value) pairs; the entry-point for sorting dicts
# ✅ sorted with lambda key — sort by any derived value without mutating the dict
# ✅ case-insensitive search — .lower() both sides of the comparison
# ✅ itertools.groupby — groups consecutive equal keys; list must be pre-sorted
#
# 🔗 BUILDS ON: Exercise 157 — Comprehensions (used for the search filter)
# 🚀 NEXT: Exercise 159 — The Grade Book
