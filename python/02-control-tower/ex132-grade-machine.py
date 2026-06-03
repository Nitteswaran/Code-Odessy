# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 132: The Grade Machine
# MODULE: Control Tower | TOPIC: if/elif/else, Input Validation
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're coding the automated grading system for Westbrook University.
# Thousands of scores pour in after every exam. The system must handle
# decimals, reject out-of-range scores, apply fine-grained letter
# grades (A+, A, A-, B+…), and generate a clean report for each student.
#
# 🎯 YOUR MISSION:
# 1) Collect student name and numeric score via input()
# 2) Validate: score must be 0–100 (float allowed)
# 3) Use if/elif/else for: A (90-100), B (80-89), C (70-79),
#    D (60-69), F (<60)
# 4) Add +/- grades: top 3 pts of range = +, bottom 3 = -
# 5) Print a formatted grade report
#
# 💡 HINT: Score 97-100 → A+, 93-96 → A, 90-92 → A-, then repeat
#    the same ±3 pattern for each letter grade.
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
def score_to_grade(score):
    """Convert a 0-100 score to a letter grade with + and - modifiers."""
    if score >= 97:   return "A+", 4.0
    elif score >= 93: return "A",  4.0
    elif score >= 90: return "A-", 3.7
    elif score >= 87: return "B+", 3.3
    elif score >= 83: return "B",  3.0
    elif score >= 80: return "B-", 2.7
    elif score >= 77: return "C+", 2.3
    elif score >= 73: return "C",  2.0
    elif score >= 70: return "C-", 1.7
    elif score >= 67: return "D+", 1.3
    elif score >= 63: return "D",  1.0
    elif score >= 60: return "D-", 0.7
    else:             return "F",  0.0

def performance_label(score):
    if score >= 90: return "Excellent"
    elif score >= 80: return "Good"
    elif score >= 70: return "Satisfactory"
    elif score >= 60: return "Passing"
    else: return "Failing"

print("=" * 46)
print("   🎓  WESTBROOK UNIVERSITY — GRADE SYSTEM")
print("=" * 46)

# Collect name
student_name = input("  Student name : ").strip() or "Unknown Student"

# Collect and validate score
while True:
    try:
        score = float(input("  Exam score   : "))
        if 0.0 <= score <= 100.0:
            break
        print("  ⚠️  Score must be between 0 and 100.")
    except ValueError:
        print("  ⚠️  Please enter a number.")

grade, gpa_points = score_to_grade(score)
performance       = performance_label(score)

print()
print("╔" + "═" * 44 + "╗")
print("║" + "     STUDENT GRADE REPORT                   "[:44] + "║")
print("╠" + "═" * 44 + "╣")
print(f"║  {'Student':<14}: {student_name:<27}║")
print(f"║  {'Score':<14}: {score:<27.1f}║")
print(f"║  {'Letter Grade':<14}: {grade:<27}║")
print(f"║  {'GPA Points':<14}: {gpa_points:<27.1f}║")
print(f"║  {'Performance':<14}: {performance:<27}║")
print("╚" + "═" * 44 + "╝")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ if/elif/else chain — Python checks each condition top-to-bottom and stops at first match
# ✅ Returning multiple values — a function can return a tuple: return "A", 4.0
# ✅ float() validation — accept decimal scores (e.g. 87.5) not just whole numbers
# ✅ try/except ValueError — catches non-numeric input before it crashes the program
#
# 🔗 BUILDS ON: Exercise 131 — while loops and input validation
# 🚀 NEXT: Exercise 133 — The FizzBuzz Remix
