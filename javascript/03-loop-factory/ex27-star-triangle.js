// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 27: The Pattern Printer
// MODULE: Loop Factory | TOPIC: Nested loops, String Repetition
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're generating the title screen for StarForge, a terminal-based space
// mining game. The game's logo is built from ASCII art — a perfect diamond
// of stars that pulses on screen when the game loads. An increasing triangle
// of stars meets a decreasing triangle to form the diamond shape. Players
// have been tweeting screenshots of it for years.
//
// 🎯 YOUR MISSION:
// 1) Print an increasing triangle: 1 star on row 1, up to 7 stars on row 7
// 2) Then print a decreasing triangle: 6 stars on row 8, down to 1 on row 13
// 3) Center each row with spaces so it forms a diamond shape
// 4) Use "*" as your star character (or ⭐ for extra style)
//
// 💡 HINT: To center a row of N stars in a diamond of max width 7:
//    spaces needed = (7 - N) / 2. Use " ".repeat(spaces) + "*".repeat(N).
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
// const MAX_WIDTH = 7; // maximum stars per row (must be odd for perfect centering)
//
// function printRow(numStars) {
//   const spaces = (MAX_WIDTH - numStars) / 2;
//   // ".repeat()" creates a string repeated N times
//   console.log(" ".repeat(spaces) + "*".repeat(numStars));
// }
//
// console.log("⭐ STARFORGE TITLE SCREEN ⭐");
// console.log("─".repeat(MAX_WIDTH + 4));
//
// // Upper triangle: 1, 3, 5, 7 stars (increasing by 2 for diamond shape)
// // Using odd numbers keeps the diamond symmetric
// for (let stars = 1; stars <= MAX_WIDTH; stars += 2) {
//   printRow(stars);
// }
//
// // Lower triangle: 5, 3, 1 stars (the mirror)
// for (let stars = MAX_WIDTH - 2; stars >= 1; stars -= 2) {
//   printRow(stars);
// }
//
// console.log("─".repeat(MAX_WIDTH + 4));
//
// // BONUS: Full square triangle (not diamond — just for learning)
// console.log("\nBonus — right-aligned triangle:");
// for (let i = 1; i <= 5; i++) {
//   // No centering — right-align by padding left
//   console.log("*".repeat(i).padStart(5));
// }
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ .repeat(n) — creates a string repeated n times ("*".repeat(3) = "***")
// ✅ Centering formula — (maxWidth - rowWidth) / 2 spaces on each side
// ✅ Stepping by 2 — for (let i = 1; i <= 7; i += 2) generates odd numbers
// ✅ Extracting to a function — printRow() avoids duplicating the centering logic
//
// 🔗 BUILDS ON: Exercise 23 — nested loop patterns
// 🚀 NEXT: Exercise 28 — The Number Reverser
