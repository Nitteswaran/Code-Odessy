// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 30: The Sum Machine
// MODULE: Loop Factory | TOPIC: for loop, Accumulator, User-defined N
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Professor Nakamura challenges her algorithms class with a deceptively simple
// task: compute the sum of integers 1 through N, the sum of only the even ones,
// and the sum of only the odd ones — but all in a single pass through the loop.
// No second loops allowed. A student who can do all three in one pass understands
// loop design. Can you?
//
// 🎯 YOUR MISSION:
// 1) Set N = 100
// 2) Write a SINGLE for loop that computes ALL THREE at once:
//    - totalSum: sum of all integers 1 to N
//    - evenSum:  sum of even numbers only
//    - oddSum:   sum of odd numbers only
// 3) Log all three results
// 4) Verify: totalSum === evenSum + oddSum (they should always match!)
//
// 💡 HINT: You can have multiple accumulators in one loop — just update each one
//    conditionally inside the same loop body. Use % 2 to detect even/odd.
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
// const N = 100;
//
// let totalSum = 0;
// let evenSum  = 0;
// let oddSum   = 0;
//
// // A single loop pass — three accumulators updated in parallel
// for (let i = 1; i <= N; i++) {
//   totalSum += i; // Always add to total
//
//   if (i % 2 === 0) {
//     evenSum += i; // Even: 2, 4, 6, ..., 100
//   } else {
//     oddSum += i;  // Odd:  1, 3, 5, ..., 99
//   }
// }
//
// console.log(`🔢 SUM MACHINE — N = ${N}`);
// console.log("─".repeat(35));
// console.log(`Total sum (1 to ${N}):  ${totalSum}`);
// console.log(`Even sum:               ${evenSum}`);
// console.log(`Odd sum:                ${oddSum}`);
// console.log("─".repeat(35));
// console.log(`Verification: ${evenSum} + ${oddSum} = ${evenSum + oddSum}`);
// console.log(`Matches total? ${evenSum + oddSum === totalSum ? "✅ YES" : "❌ NO"}`);
//
// // BONUS: The mathematical shortcut (no loop needed!)
// // Sum 1..N = N*(N+1)/2
// const formulaTotal = N * (N + 1) / 2;
// console.log(`\n📐 Formula shortcut: ${N}×${N+1}/2 = ${formulaTotal} ✅`);
//
// // Sum of even 1..N = N/2 * (N/2 + 1)  [when N is even]
// const formulaEven = (N / 2) * (N / 2 + 1);
// console.log(`📐 Even sum formula: ${formulaEven} ✅`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Multiple accumulators — one loop can track several running totals simultaneously
// ✅ % 2 === 0 for even, % 2 !== 0 for odd — the fundamental parity check
// ✅ Verification pattern — computing the same thing two ways and comparing (great for debugging!)
// ✅ N*(N+1)/2 — the famous Gaussian formula for sum of 1..N (no loop required!)
//
// 🔗 BUILDS ON: All Loop Factory exercises (21-29)
// 🚀 NEXT: Exercise 31 — The Calculator Toolbox (Module 04: Function Workshop)
