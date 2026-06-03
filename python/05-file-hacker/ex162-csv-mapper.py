# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 162: The CSV Mapper
# MODULE: File Hacker | TOPIC: File I/O, CSV Parsing, String Split
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your data import system receives CSV files from clients every morning.
# A new client just sent students.csv but you don't have pandas installed.
# No problem — real engineers can parse CSV with nothing but the standard library.
# Build the whole pipeline: write, read, parse, analyze, and filter.
#
# 🎯 YOUR MISSION:
# 1) Create students.csv in code (write it first) with: name, age, grade, score
# 2) Read and parse manually using split(",")
# 3) Print as a formatted table with aligned headers
# 4) Compute: average score, highest scorer, grade distribution
# 5) Write filtered results (score > 80) to filtered.csv
#
# 💡 HINT: strip() removes leading/trailing whitespace — always strip CSV values!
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

# ── STEP 1: Write the CSV file ─────────────────────────────────────────────────
csv_data = """name,age,grade,score
Alice Johnson,17,A,95
Bob Martinez,16,B,78
Carol Chen,17,A,91
David Kim,16,C,64
Emma Wilson,18,A,88
Frank Lopez,17,B,82
Grace Patel,16,C,71
Henry Brown,18,B,85
Iris Taylor,17,A,93
Jake Anderson,16,D,55
"""

with open("students.csv", "w") as f:
    f.write(csv_data)

print("✅ students.csv created\n")

# ── STEP 2: Read and parse manually ───────────────────────────────────────────
with open("students.csv", "r") as f:
    lines = f.readlines()

headers = [h.strip() for h in lines[0].split(",")]
students = []

for line in lines[1:]:                        # Skip header row
    if line.strip():                           # Skip blank lines
        values = [v.strip() for v in line.split(",")]
        student = dict(zip(headers, values))  # Pair headers with values
        student["score"] = int(student["score"])
        student["age"] = int(student["age"])
        students.append(student)

# ── STEP 3: Print formatted table ─────────────────────────────────────────────
print("═" * 55)
print(f"{'NAME':<20} {'AGE':>4} {'GRADE':>6} {'SCORE':>6}")
print("─" * 55)
for s in students:
    print(f"{s['name']:<20} {s['age']:>4} {s['grade']:>6} {s['score']:>6}")
print("═" * 55)

# ── STEP 4: Statistics ─────────────────────────────────────────────────────────
scores = [s["score"] for s in students]
avg_score = sum(scores) / len(scores)
highest = max(students, key=lambda s: s["score"])

grade_dist = {}
for s in students:
    grade_dist[s["grade"]] = grade_dist.get(s["grade"], 0) + 1

print(f"\n📊 CLASS STATISTICS")
print(f"   Average score  : {avg_score:.1f}")
print(f"   Highest scorer : {highest['name']} ({highest['score']})")
print(f"   Grade breakdown:")
for grade in sorted(grade_dist):
    bar = "█" * grade_dist[grade]
    print(f"     {grade}: {bar} ({grade_dist[grade]} students)")

# ── STEP 5: Write filtered.csv (score > 80) ────────────────────────────────────
top_students = [s for s in students if s["score"] > 80]

with open("filtered.csv", "w") as f:
    f.write(",".join(headers) + "\n")
    for s in top_students:
        row = f"{s['name']},{s['age']},{s['grade']},{s['score']}\n"
        f.write(row)

print(f"\n✅ filtered.csv written — {len(top_students)} students with score > 80")

# Verify by reading back
with open("filtered.csv", "r") as f:
    print("\n📄 filtered.csv contents:")
    print(f.read())
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ Manual CSV parsing — split(",") + strip() handles basic CSVs without pandas
# ✅ zip(headers, values) — elegantly maps column names to row values as a dict
# ✅ f-string alignment — :<20 left-aligns, :>6 right-aligns for clean tables
# ✅ List comprehensions for filtering — [s for s in students if condition]
# ✅ dict.get(key, default) — safe dictionary lookup with fallback value

# 🔗 BUILDS ON: Exercise 161 — File modes (read/write)
# 🚀 NEXT: Exercise 163 — The JSON Vault
