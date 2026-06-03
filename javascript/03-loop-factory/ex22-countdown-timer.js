// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 22: The Countdown Timer
// MODULE: Loop Factory | TOPIC: for loop (decrement), String Interpolation
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Mission Control is ready. The orbital insertion burn window opens in
// exactly 10 seconds. The countdown must be precise, with increasing urgency
// in the final seconds. At T-minus zero, the main engine ignites and history
// is made. Your job: write the countdown software that's been counting down
// for every launch since Apollo.
//
// 🎯 YOUR MISSION:
// 1) Write a for loop that starts at 10 and counts DOWN to 0
// 2) At each number, log "T-[N]" (e.g., "T-10", "T-9"...)
// 3) At 3, 2, 1 — add a "⚠️" prefix for urgency
// 4) At 0 — instead of "T-0", log: "🚀 IGNITION! WE HAVE LIFTOFF!"
//
// 💡 HINT: A decrementing for loop starts high and uses i-- to count down:
//    for (let i = 10; i >= 0; i--) { ... }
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
// console.log("🛸 LAUNCH SEQUENCE INITIATED");
// console.log("─".repeat(30));
//
// for (let i = 10; i >= 0; i--) {
//   if (i === 0) {
//     // Special case: liftoff!
//     console.log("🚀 IGNITION! WE HAVE LIFTOFF!");
//   } else if (i <= 3) {
//     // Final countdown — add urgency marker
//     console.log(`⚠️  T-${i}`);
//   } else {
//     // Standard countdown
//     console.log(`   T-${i}`);
//   }
// }
//
// console.log("─".repeat(30));
// console.log("🌍 Orbital insertion burn in 90 seconds.");
//
// // BONUS: Decrement by 2 (for a 2-second-per-tick timer)
// console.log("\nBonus — every 2 seconds:");
// for (let i = 10; i >= 0; i -= 2) {
//   console.log(`   T-${i}`);
// }
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Decrementing for loop — i-- decreases i by 1 each iteration
// ✅ Counting down — changing the condition to i >= 0 and using i-- vs i++
// ✅ i -= 2 — you can decrement by any amount, not just 1
// ✅ Special-casing i === 0 — handle the boundary differently inside a loop
//
// 🔗 BUILDS ON: Exercise 21 — basic for loop structure
// 🚀 NEXT: Exercise 23 — The Multiplication Table
