// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 37: The Secret Counter
// MODULE: Function Workshop | TOPIC: Closures, Private State
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the vote-tallying engine for ElectSecure, a tamper-resistant
// online voting system. The raw vote count must be completely hidden from outside
// code — no one can directly access or set it. The count can only change through
// controlled functions: increment, decrement, and reset. This is your first
// encounter with closures — one of JavaScript's most powerful (and beautiful) ideas.
//
// 🎯 YOUR MISSION:
// 1) Write a function createCounter() that returns an object with 4 methods:
//    - increment() — adds 1 to the count
//    - decrement() — subtracts 1 (can't go below 0)
//    - reset() — resets count to 0
//    - getCount() — returns the current count
// 2) The count variable must be PRIVATE — inaccessible from outside
// 3) Create two independent counters and show they don't share state
// 4) Demonstrate the privacy: try to access counter.count directly
//
// 💡 HINT: A closure is when an inner function "remembers" variables from its
//    outer function even after the outer function has returned. Look up
//    "JavaScript closure". Real engineers look things up — that's not cheating.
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
// function createCounter(startValue = 0) {
//   // 'count' is private — it lives in the closure scope
//   // It cannot be accessed from outside this function
//   let count = startValue;
//
//   // The returned object's methods all close over the same 'count' variable
//   return {
//     increment() {
//       count++;
//       console.log(`  ➕ incremented → ${count}`);
//     },
//     decrement() {
//       if (count > 0) {
//         count--;
//         console.log(`  ➖ decremented → ${count}`);
//       } else {
//         console.log(`  ⚠️  already at 0, cannot go below`);
//       }
//     },
//     reset() {
//       count = 0;
//       console.log(`  🔄 reset → 0`);
//     },
//     getCount() {
//       return count;
//     },
//   };
// }
//
// // Two independent counters — each has its OWN private count
// const votesA = createCounter();
// const votesB = createCounter(10); // start at 10
//
// console.log("🗳️  VOTE COUNTER A:");
// votesA.increment();
// votesA.increment();
// votesA.increment();
// votesA.decrement();
// console.log(`  Total A: ${votesA.getCount()}`);
//
// console.log("\n🗳️  VOTE COUNTER B (started at 10):");
// votesB.increment();
// console.log(`  Total B: ${votesB.getCount()}`);
//
// // Privacy demonstration:
// console.log("\n🔒 Privacy check:");
// console.log(`  votesA.count = ${votesA.count}`); // undefined — private!
// console.log(`  But votesA.getCount() = ${votesA.getCount()}`); // 2 — accessible through method
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Closure — a function retains access to its outer function's variables even after the outer returns
// ✅ Private state — variables inside a function are inaccessible from outside (genuine encapsulation)
// ✅ Independent instances — each createCounter() call creates its own separate closed-over variable
// ✅ Method shorthand — { increment() {} } instead of { increment: function() {} }
//
// 🔗 BUILDS ON: Exercise 31-36 — functions and return values
// 🚀 NEXT: Exercise 38 — The Memoizer
