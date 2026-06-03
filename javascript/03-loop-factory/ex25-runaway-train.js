// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 25: The Runaway Train
// MODULE: Loop Factory | TOPIC: while loop, Accumulator, break
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A freight train has lost its brakes on a mountain descent. Each minute,
// it travels faster — minute 1 covers 10km, minute 2 covers 20km, minute 3
// covers 30km, and so on. Emergency services need to know: at exactly what
// minute does the train cross 500km from the station, and how far has it
// gone at that point? They're positioning rescue teams right now.
//
// 🎯 YOUR MISSION:
// 1) Use a while loop
// 2) Track: totalDistance (starts at 0) and minutes (starts at 0)
// 3) Each iteration: minutes++ and totalDistance += minutes * 10
// 4) Break when totalDistance exceeds 500
// 5) Log: "🚂 Crossed 500km after X minutes, at Xkm total"
//
// 💡 HINT: The pattern here is a "triangular number": after N minutes the train
//    has gone 10 + 20 + 30 + ... + N*10 = 10 * N*(N+1)/2 km total.
//    Your loop should verify this mathematically. Real engineers look things up.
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
// let totalDistance = 0;
// let minutes = 0;
//
// // Log the journey minute by minute
// console.log("🚂 RUNAWAY TRAIN TRACKER");
// console.log("─".repeat(35));
//
// while (totalDistance <= 500) {
//   minutes++;
//   const distanceThisMinute = minutes * 10;
//   totalDistance += distanceThisMinute;
//
//   console.log(`   Minute ${String(minutes).padStart(2)}: +${distanceThisMinute}km → ${totalDistance}km total`);
//
//   if (totalDistance > 500) {
//     break; // Exit the loop — the threshold was crossed this iteration
//   }
// }
//
// console.log("─".repeat(35));
// console.log(`🚨 Crossed 500km after ${minutes} minutes, at ${totalDistance}km total!`);
//
// // BONUS: Verify with the triangular number formula
// // Sum of 1+2+3...+n = n*(n+1)/2, times 10
// const formulaResult = 10 * (minutes * (minutes + 1) / 2);
// console.log(`📐 Formula check: 10 × ${minutes}×${minutes+1}/2 = ${formulaResult}km ✅`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ while loop with break — use break when the exit condition is checked inside the loop body
// ✅ Accumulating a running total — classic pattern: total += newAmount each iteration
// ✅ Loop variable dependencies — distanceThisMinute depends on the current minutes value
// ✅ Logging inside a loop — tracing execution helps understand loop behavior
//
// 🔗 BUILDS ON: Exercise 24 — while loop pattern
// 🚀 NEXT: Exercise 26 — The FizzBuzz Hacker
