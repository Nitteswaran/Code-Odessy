// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 40: The Recursion Ladder
// MODULE: Function Workshop | TOPIC: Recursion, Base Case
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're mentoring a junior engineer who's heard of recursion but finds it
// mysterious. You decide to make it visible: instead of just computing factorial,
// you'll log every step of the call stack as it descends and then unwinds.
// When they see it printed out like a ladder going down and back up, the
// concept clicks instantly. This is that lesson.
//
// 🎯 YOUR MISSION:
// 1) Write a recursive function factorial(n) with a clear base case at n === 0
// 2) Log when each call is MADE: "factorial(5) calls factorial(4)"
// 3) Log when each call RETURNS: "factorial(4) returns 24"
// 4) Handle the base case clearly: "factorial(0) = 1 (base case!)"
// 5) Calculate factorial(6) and display the full call tree
//
// 💡 HINT: Recursion has two parts: the BASE CASE (stops the recursion) and the
//    RECURSIVE CASE (calls itself with a smaller input). Without a base case,
//    you get infinite recursion (like infinite loops, but worse).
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
// function factorial(n, depth = 0) {
//   const indent = "  ".repeat(depth); // Indent to show call depth visually
//
//   // BASE CASE: factorial(0) = 1 by definition
//   if (n === 0) {
//     console.log(`${indent}🔵 factorial(0) = 1 ← base case!`);
//     return 1;
//   }
//
//   // RECURSIVE CASE: n! = n × (n-1)!
//   console.log(`${indent}⬇️  factorial(${n}) calls factorial(${n - 1})`);
//
//   const result = n * factorial(n - 1, depth + 1);
//
//   console.log(`${indent}⬆️  factorial(${n}) returns ${result}`);
//   return result;
// }
//
// // Guard for negative numbers
// function safeFact(n) {
//   if (n < 0)  return "Error: factorial undefined for negative numbers";
//   if (!Number.isInteger(n)) return "Error: factorial requires an integer";
//   return factorial(n);
// }
//
// console.log("🧮 RECURSION LADDER — factorial(6)");
// console.log("─".repeat(40));
// const answer = factorial(6);
// console.log("─".repeat(40));
// console.log(`✅ 6! = ${answer}`);
// // 6! = 720
//
// // Also show smaller examples for clarity
// console.log("\n📊 Quick reference:");
// for (let i = 0; i <= 7; i++) {
//   console.log(`  ${i}! = ${safeFact(i)}`);
// }
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Recursion — a function calling itself with a smaller/simpler version of the problem
// ✅ Base case — the condition where recursion STOPS (n === 0 for factorial)
// ✅ Call stack — each recursive call adds a frame; they resolve in reverse order (LIFO)
// ✅ Depth parameter — passing depth through recursive calls enables visual indentation
//
// 🔗 BUILDS ON: All Function Workshop exercises (31-39)
// 🚀 NEXT: Exercise 41 — The Playlist Shuffler (Module 05: Array Dungeons)
