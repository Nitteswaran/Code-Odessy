// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 38: The Memoizer
// MODULE: Function Workshop | TOPIC: Closures, Caching, Higher-Order Functions
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your physics simulation app calls a massively expensive calculation thousands
// of times per frame — and often with the same inputs. A senior engineer reviews
// your code and says three words: "Have you memoized?" You hadn't. Now you will.
// Memoization caches function results so repeated calls with the same arguments
// return instantly from memory instead of recomputing. It's one of the oldest
// optimization tricks in computer science.
//
// 🎯 YOUR MISSION:
// 1) Write a memoize(fn) function that wraps any function and caches its results
// 2) The cache is an object stored in the closure
// 3) Write an "expensive" test function (use a loop to simulate computation time)
// 4) Wrap it with memoize()
// 5) Call it twice with the same argument — show first call computes, second hits cache
//
// 💡 HINT: Use Date.now() to measure time before and after a call. The cache
//    key should be the stringified arguments. Look up "higher-order function JavaScript".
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
// // Higher-order function: takes a function, returns a new (enhanced) function
// function memoize(fn) {
//   const cache = {}; // private closure variable — persists between calls
//
//   return function(...args) {
//     // Create a cache key from the arguments (stringify handles multiple args)
//     const key = JSON.stringify(args);
//
//     if (key in cache) {
//       console.log(`  ⚡ Cache HIT for args ${key} → ${cache[key]}`);
//       return cache[key];
//     }
//
//     console.log(`  🔄 Cache MISS for args ${key} — computing...`);
//     const result = fn(...args); // Call the original function
//     cache[key] = result;        // Store in cache
//     return result;
//   };
// }
//
// // Simulated expensive computation: sum 1..n (with a busy loop for fake delay)
// function expensiveSum(n) {
//   let sum = 0;
//   for (let i = 1; i <= n; i++) sum += i;
//   // Simulate extra work
//   for (let i = 0; i < 1e7; i++) {} // busy loop
//   return sum;
// }
//
// const fastSum = memoize(expensiveSum);
//
// console.log("🧠 MEMOIZER DEMO");
// console.log("─".repeat(35));
//
// let start = Date.now();
// console.log(`\nCall 1 — fastSum(1000):`);
// const r1 = fastSum(1000);
// console.log(`  Result: ${r1} | Time: ${Date.now() - start}ms`);
//
// start = Date.now();
// console.log(`\nCall 2 — fastSum(1000) again:`);
// const r2 = fastSum(1000);
// console.log(`  Result: ${r2} | Time: ${Date.now() - start}ms`); // Near 0ms!
//
// start = Date.now();
// console.log(`\nCall 3 — fastSum(2000) (new argument):`);
// const r3 = fastSum(2000);
// console.log(`  Result: ${r3} | Time: ${Date.now() - start}ms`); // Slow again
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Higher-order function — a function that takes a function as input and/or returns a function
// ✅ Memoization — caching computation results keyed by inputs; classic performance optimization
// ✅ ...args (rest parameters) — captures all arguments into an array; works for any number of params
// ✅ JSON.stringify(args) — converts an array of arguments into a stable cache key string
//
// 🔗 BUILDS ON: Exercise 37 — closure and private state
// 🚀 NEXT: Exercise 39 — The Function Chain
