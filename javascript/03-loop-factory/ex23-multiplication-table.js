// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 23: The Multiplication Table
// MODULE: Loop Factory | TOPIC: Nested for loops
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building MathQuest, an educational game for kids learning multiplication.
// The app needs to display a beautiful, perfectly aligned 12×12 multiplication
// table as its reference card. Every number must line up in its column so that
// kids can scan down any row or column instantly. Misaligned columns would be
// confusing — and your boss would not be pleased.
//
// 🎯 YOUR MISSION:
// 1) Use nested for loops: outer loop i from 1 to 12, inner loop j from 1 to 12
// 2) Calculate i * j for each cell
// 3) Align columns with .padStart() so every number is the same width
// 4) Print a header row (1 through 12) and left column labels
//
// 💡 HINT: The biggest number is 144 (3 digits). padStart(4) gives each cell
//    exactly 4 characters of width. Look up "process.stdout.write" if you want
//    to print without a newline at the end of each cell.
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
// const CELL_WIDTH = 4;
//
// // Header row: label column + numbers 1-12
// let header = "    "; // 4-space indent for the row label column
// for (let j = 1; j <= 12; j++) {
//   header += String(j).padStart(CELL_WIDTH);
// }
// console.log(header);
// console.log("─".repeat(4 + 12 * CELL_WIDTH));
//
// // Data rows: outer loop = row (i), inner loop = column (j)
// for (let i = 1; i <= 12; i++) {
//   // Row label (left column), right-aligned in 3 chars + separator
//   let row = String(i).padStart(3) + "|";
//
//   for (let j = 1; j <= 12; j++) {
//     const product = i * j;
//     row += String(product).padStart(CELL_WIDTH);
//   }
//
//   console.log(row);
// }
//
// // BONUS: Print just the diagonal (where i === j)
// console.log("\n📐 Perfect squares (diagonal):");
// for (let i = 1; i <= 12; i++) {
//   process.stdout.write(`${i*i} `);
// }
// console.log(); // newline at end
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Nested for loops — the inner loop runs completely for each iteration of the outer loop
// ✅ Building rows as strings — concatenating in the inner loop, logging once per row
// ✅ .padStart(width) — right-aligns numbers in fixed-width columns
// ✅ Outer = rows, inner = columns — the fundamental nested loop mental model
//
// 🔗 BUILDS ON: Exercise 21-22 — for loop fundamentals
// 🚀 NEXT: Exercise 24 — The Fibonacci Heist
