// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 35: The Grade Calculator
// MODULE: Function Workshop | TOPIC: Functions, Conditionals, Return
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the grading module for AcademyOnline, a platform where
// students from 80 countries take courses and earn certifications. After
// each assessment, the system returns not just a letter grade but a full
// personalized report — GPA equivalent and a motivational message tailored
// to their performance level. Encouragement is part of the curriculum.
//
// 🎯 YOUR MISSION:
// 1) Write a function gradeReport(score) that returns an object: {letter, gpa, message}
// 2) Grade scale:
//    90-100 → A, 4.0 | 80-89 → B, 3.0 | 70-79 → C, 2.0
//    60-69 → D, 1.0  | below 60 → F, 0.0
// 3) Write a creative motivational message for each grade
// 4) Test with at least 5 different scores: 98, 85, 73, 61, 45
// 5) Print a formatted report card for each
//
// 💡 HINT: Return an object literal from the function: return { letter, gpa, message };
//    Use shorthand property names when the variable name matches the property name.
//    Real engineers look things up — that's not cheating.
//
// ────────────────────────────────────────────────────
// ✏️  YOUR CODE BELOW:
// ────────────────────────────────────────────────────




// ═══════════════════════════════════════════════════════
// 📖 ANSWER — Only peek after you've genuinely tried!
//
//
//
//
//
//
// ────────────────────────────────────────────────────
// function gradeReport(score) {
//   let letter, gpa, message;
//
//   if (score >= 90) {
//     letter  = "A";
//     gpa     = 4.0;
//     message = "Outstanding! You're operating at expert level. Keep dominating.";
//   } else if (score >= 80) {
//     letter  = "B";
//     gpa     = 3.0;
//     message = "Solid work! You understand the material well. Push for that A next time.";
//   } else if (score >= 70) {
//     letter  = "C";
//     gpa     = 2.0;
//     message = "You passed! Review the sections you stumbled on — they'll come up again.";
//   } else if (score >= 60) {
//     letter  = "D";
//     gpa     = 1.0;
//     message = "You scraped by. A targeted study session will make a huge difference.";
//   } else {
//     letter  = "F";
//     gpa     = 0.0;
//     message = "This one didn't go your way — but failure is data. Regroup and retry.";
//   }
//
//   // Object shorthand: { letter } is same as { letter: letter }
//   return { score, letter, gpa, message };
// }
//
// function printReportCard(score) {
//   const report = gradeReport(score);
//   console.log(`┌─────────────────────────────────┐`);
//   console.log(`│  Score: ${String(report.score).padEnd(4)} Grade: ${report.letter}  GPA: ${report.gpa.toFixed(1)}  │`);
//   console.log(`│  "${report.message}"`.slice(0, 35).padEnd(35) + `│`);
//   console.log(`└─────────────────────────────────┘`);
// }
//
// [98, 85, 73, 61, 45].forEach(score => {
//   const r = gradeReport(score);
//   console.log(`Score: ${r.score} → ${r.letter} (GPA ${r.gpa}) — ${r.message}`);
// });
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Returning objects — functions can bundle multiple related values into one return
// ✅ Object shorthand — { letter } instead of { letter: letter } when names match
// ✅ Structured report — separating computation (gradeReport) from display (printReportCard)
// ✅ .forEach() — cleaner than a for loop for iterating an array when you don't need the index
//
// 🔗 BUILDS ON: Exercise 33 — returning objects from functions
// 🚀 NEXT: Exercise 36 — The Tip Calculator
