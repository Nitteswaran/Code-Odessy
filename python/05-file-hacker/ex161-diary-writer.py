# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 161: The Diary Writer
# MODULE: File Hacker | TOPIC: File I/O, open(), read/write/append modes
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building a personal journal app. Every time it runs,
# it appends a new dated entry so your memories are never lost.
# You can also scroll back through every entry you've ever written.
# Today you'll master the three essential file modes: 'w', 'a', and 'r'.
#
# 🎯 YOUR MISSION:
# 1) Create diary.txt if it doesn't exist (or open in append mode — same effect)
# 2) Append a new entry with today's date and a hardcoded message
# 3) Read and print ALL past entries in the diary
# 4) Count the total number of entries
# 5) Show the difference between 'w' (overwrites) and 'a' (appends) with a warning comment
#
# 💡 HINT: Use `with open(filename, mode) as f:` — it auto-closes the file safely.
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
import datetime

DIARY_FILE = "diary.txt"

# ── MODE 'a': Append — adds to the end, never erases ──────────────────────────
# ⚠️  WARNING: Using mode 'w' here would WIPE the entire diary on every run!
#              Always use 'a' for logs, diaries, and journals.

today = datetime.date.today().strftime("%A, %B %d, %Y")
new_entry = f"\n[{today}]\nDear Diary, today I learned about Python file I/O and it was enlightening.\n"

with open(DIARY_FILE, "a") as f:          # 'a' = append, creates file if missing
    f.write(new_entry)

print("✅ New entry added to diary!\n")

# ── MODE 'r': Read — opens for reading only ────────────────────────────────────
with open(DIARY_FILE, "r") as f:
    content = f.read()                    # Read entire file as one string

print("═" * 50)
print("📔  MY DIARY")
print("═" * 50)
print(content)

# Count entries by counting our date markers
with open(DIARY_FILE, "r") as f:
    lines = f.readlines()                 # List of lines

entry_count = sum(1 for line in lines if line.startswith("["))
print(f"📊 Total entries in diary: {entry_count}")

# ── MODE 'w': Write — DANGER: completely overwrites ────────────────────────────
# Uncomment below to see 'w' in action — it will ERASE all diary entries!
# with open("temp_demo.txt", "w") as f:
#     f.write("This overwrites everything that was here before.\n")
# print("⚠️  'w' mode overwrote the file completely!")

# ── DEMO: Write a separate temporary file to show 'w' safely ──────────────────
with open("temp_demo.txt", "w") as f:
    f.write("First write — this is the only content.\n")

with open("temp_demo.txt", "w") as f:    # Second 'w' erases the first write!
    f.write("Second write — first content is GONE.\n")

with open("temp_demo.txt", "r") as f:
    print("\n🔍 temp_demo.txt after two 'w' opens:")
    print(f.read())

print("Notice: only the SECOND write survives — that's 'w' mode!")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ open() modes — 'r' reads, 'w' overwrites (danger!), 'a' appends safely
# ✅ with statement — automatically closes file even if an exception occurs
# ✅ read() vs readlines() — read() returns a single string; readlines() returns a list
# ✅ write() — writes a string; use '\n' to add line breaks manually
# ✅ append mode creates file — if the file doesn't exist, 'a' creates it automatically

# 🔗 BUILDS ON: Starting fresh! (Basic Python skills from earlier modules)
# 🚀 NEXT: Exercise 162 — The CSV Mapper
