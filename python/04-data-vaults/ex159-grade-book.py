# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 159: The Grade Book
# MODULE: Data Vaults | TOPIC: Dict of Lists, Aggregation
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# An online school's tracking system stores each student's assignment
# scores as a list in a dict. You'll build every report a teacher
# needs: individual averages, class statistics, the top performer,
# struggling students who need support, and per-assignment trends.
#
# 🎯 YOUR MISSION:
# 1) gradebook with 6 students, 5 scores each
# 2) student_average(name) → float
# 3) class_average() → float
# 4) top_student() → name with highest average
# 5) struggling_students(threshold=65) → list of names
# 6) assignment_averages() → average per position across all students
# 7) print_report_card(name) — formatted card with letter grade
#
# 💡 HINT: zip(*gradebook.values()) transposes rows→cols so you can average per assignment.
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

# ── 1: Gradebook ─────────────────────────────────────
gradebook = {
    "Alice":   [85, 92, 78, 95, 88],
    "Bob":     [62, 70, 68, 75, 71],
    "Carol":   [91, 88, 94, 97, 93],
    "Dave":    [55, 60, 58, 63, 50],
    "Eve":     [78, 74, 80, 76, 82],
    "Frank":   [45, 52, 48, 55, 60],
}

ASSIGNMENTS = ["HW1", "HW2", "HW3", "Midterm", "Final"]


# ── Helper: numeric grade → letter ───────────────────
def letter_grade(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"


# ── 2: Student average ────────────────────────────────
def student_average(name):
    if name not in gradebook:
        raise KeyError(f"Student '{name}' not found.")
    scores = gradebook[name]
    return sum(scores) / len(scores)


# ── 3: Class average ──────────────────────────────────
def class_average():
    all_scores = [score for scores in gradebook.values() for score in scores]
    return sum(all_scores) / len(all_scores)


# ── 4: Top student ────────────────────────────────────
def top_student():
    return max(gradebook.keys(), key=student_average)


# ── 5: Struggling students ────────────────────────────
def struggling_students(threshold=65):
    return [name for name in gradebook if student_average(name) < threshold]


# ── 6: Per-assignment averages ────────────────────────
def assignment_averages():
    """Average score for each assignment position across all students."""
    columns = zip(*gradebook.values())   # transpose: rows→cols
    return [sum(col) / len(col) for col in columns]


# ── 7: Formatted report card ──────────────────────────
def print_report_card(name):
    if name not in gradebook:
        print(f"Student '{name}' not found.")
        return
    scores = gradebook[name]
    avg    = student_average(name)
    grade  = letter_grade(avg)
    width  = 38

    print("\n" + "╔" + "═" * (width - 2) + "╗")
    print(f"║{'REPORT CARD':^{width - 2}}║")
    print(f"║{'Student: ' + name:^{width - 2}}║")
    print("╠" + "═" * (width - 2) + "╣")

    for assignment, score in zip(ASSIGNMENTS, scores):
        bar    = "▓" * int(score / 5)
        letter = letter_grade(score)
        print(f"║  {assignment:<10} {score:>3}  {letter}  {bar:<17}║")

    print("╠" + "═" * (width - 2) + "╣")
    print(f"║  {'Average:':10} {avg:>6.1f}  {grade}                   ║")
    print("╚" + "═" * (width - 2) + "╝")


# ── Demo ──────────────────────────────────────────────
print("=== Class Overview ===")
print(f"{'Name':<10} {'Avg':>6}  {'Grade'}")
print("-" * 28)
for name in sorted(gradebook, key=student_average, reverse=True):
    avg = student_average(name)
    print(f"{name:<10} {avg:>6.1f}   {letter_grade(avg)}")

print(f"\nClass average : {class_average():.1f}")
print(f"Top student   : {top_student()}")
print(f"Struggling    : {struggling_students(threshold=65)}")

print("\n=== Per-Assignment Averages ===")
avgs = assignment_averages()
for assignment, avg in zip(ASSIGNMENTS, avgs):
    bar = "▓" * int(avg / 5)
    print(f"  {assignment:<10} {avg:>5.1f}  {bar}")

print_report_card("Alice")
print_report_card("Frank")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ dict of lists — a simple but powerful pattern for tabular data
# ✅ zip(*dict.values()) — transposes a "matrix" stored as a dict of lists
# ✅ max/min with key — finds the extreme element by a computed metric
# ✅ letter_grade helper — encapsulate repeated logic into a small pure function
#
# 🔗 BUILDS ON: Exercise 158 — Dict sorting and iteration patterns
# 🚀 NEXT: Exercise 160 — The Bag of Words
