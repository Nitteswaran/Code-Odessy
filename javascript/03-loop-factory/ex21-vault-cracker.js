// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 21: The Vault Cracker
// MODULE: Loop Factory | TOPIC: for loop, Modulo Operator
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A digital vault at QuantumBank is protected by a pattern lock. The vault
// firmware was written by an eccentric engineer who loved multiples of 7.
// The vault will only open when it receives the correct sequence of numbers
// between 1 and 100 that are divisible by 7 — transmitted in order.
// Generate this sequence before the timer runs out.
//
// 🎯 YOUR MISSION:
// 1) Write a for loop that counts from 1 to 100
// 2) Use the % (modulo) operator to find numbers evenly divisible by 7
// 3) Collect the qualifying numbers into an array
// 4) After the loop, log: "🔓 Vault sequence: [7, 14, 21...] — 14 numbers total"
//
// 💡 HINT: The modulo operator (%) gives you the remainder of division.
//    If num % 7 === 0, the number is divisible by 7 (no remainder).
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
// const sequence = [];
//
// for (let i = 1; i <= 100; i++) {
//   // % (modulo) returns the remainder of division
//   // 7 % 7 = 0, 14 % 7 = 0, 15 % 7 = 1 (not divisible)
//   if (i % 7 === 0) {
//     sequence.push(i);
//   }
// }
//
// console.log(`🔓 Vault sequence: [${sequence.join(", ")}]`);
// console.log(`   — ${sequence.length} numbers total`);
// // Output: [7, 14, 21, 28, 35, 42, 49, 56, 63, 70, 77, 84, 91, 98]
//
// // BONUS: Find multiples of BOTH 3 and 7 (divisible by 21)
// const both = [];
// for (let i = 1; i <= 100; i++) {
//   if (i % 3 === 0 && i % 7 === 0) both.push(i);
// }
// console.log(`🎯 Divisible by both 3 and 7: [${both.join(", ")}]`);
// // Output: [21, 42, 63, 84]
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ for loop — the classic structure: initialization; condition; increment
// ✅ % (modulo) — returns the remainder; if 0, the number divides evenly
// ✅ .push() — adds an element to the end of an array
// ✅ Accumulator array — building a collection by pushing results inside a loop
//
// 🔗 BUILDS ON: Starting fresh in Module 03!
// 🚀 NEXT: Exercise 22 — The Countdown Timer
