# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 130: The Multiline Poet
# MODULE: Python Bootcamp | TOPIC: Triple Quotes, String Escapes, Print Formatting
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building a poetry display app for a literary website.
# Poems need perfect formatting: indentation, line breaks, special
# characters, and styled separators between stanzas. A raw string
# dump won't do — every line must breathe and every stanza must stand.
#
# 🎯 YOUR MISSION:
# 1) Write a short 3-stanza poem using triple-quoted strings
# 2) Include: tab indentation in some lines, an em dash (—),
#    and an italics marker (*word*)
# 3) Print with stanza numbers
# 4) Print the word count per stanza
# 5) Print the total line count across all stanzas
#
# 💡 HINT: Triple quotes: """text""" or '''text''' preserve newlines.
#    Count words with len(stanza.split()); count lines with stanza.count("\n")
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
stanza1 = """\
The code compiles at midnight—
\ta single green light blinks,
the cursor waits, *patient*,
\tfor the thought that links."""

stanza2 = """\
No bug is born of malice,
\tonly *hurried* human thought—
each error is a teacher,
\teach fix, a lesson bought."""

stanza3 = """\
So close the IDE at morning,
\tstep outside into the air.
The *best* solutions surface
\twhen you forget they're there."""

stanzas = [stanza1, stanza2, stanza3]
title   = "Ode to the Late-Night Coder"
author  = "A. Pythonista"

sep = "─" * 46

print("=" * 46)
print(f"  {title}")
print(f"  by {author}")
print("=" * 46)

total_lines = 0
for i, stanza in enumerate(stanzas, start=1):
    lines      = stanza.strip().split("\n")
    word_count = len(stanza.split())
    line_count = len(lines)
    total_lines += line_count

    print(f"\n  [ Stanza {i} ]")
    print(sep)
    for line in lines:
        print(f"  {line}")
    print(sep)
    print(f"  Lines: {line_count}  |  Words: {word_count}")

print()
print(f"  Total stanzas : {len(stanzas)}")
print(f"  Total lines   : {total_lines}")
total_words = sum(len(s.split()) for s in stanzas)
print(f"  Total words   : {total_words}")
print("=" * 46)

# Demo: string escape characters
print("\n  ── String Escape Reference ────────────")
print("  Newline    : line1\\nline2")
print("  Tab        : col1\\tcol2  →  col1\tcol2")
print("  Em dash    : — (direct Unicode in source)")
print("  Backslash  : \\\\  →  \\")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Triple quotes — """...""" captures multi-line strings with newlines intact
# ✅ \t and \n — tab and newline escape sequences control layout
# ✅ .split("\n") — breaks a multi-line string into a list of individual lines
# ✅ Backslash at end of triple-quote line (\) — suppresses the opening newline
#
# 🔗 BUILDS ON: Exercise 129 — Number formatting and f-strings
# 🚀 NEXT: Exercise 131 — The Password Gate (Module 02!)
