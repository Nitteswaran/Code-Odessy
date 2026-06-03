// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 44: The Flatlist Builder
// MODULE: Array Dungeons | TOPIC: flat(), reduce(), Recursion
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// DataFusion's ETL pipeline receives nested arrays of unknown depth from five
// different legacy systems. Some are nested one level deep, some three, some
// arbitrarily deep. Before processing, everything must be completely flattened
// into a single-level array. You'll implement three different approaches —
// the built-in easy way, the recursive hard way, and the reduce() medium way.
//
// 🎯 YOUR MISSION:
// 1) Start with: const nested = [1, [2, [3, [4, [5]]]]]
// 2) Method 1: flat(1) — flatten only one level
// 3) Method 2: flat(Infinity) — flatten all levels
// 4) Method 3: Write your own flattenDeep(arr) recursively
// 5) All three should eventually produce [1, 2, 3, 4, 5] for full flattening
//
// 💡 HINT: For recursive flattening, check each element: if it's an array,
//    recursively flatten it; if not, just include it. Look up "Array.isArray()".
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
// const nested = [1, [2, [3, [4, [5]]]]];
// const nested2 = [1, [2, 3], [4, [5, [6, 7]]], 8]; // More complex test
//
// // METHOD 1: flat(1) — only removes ONE level of nesting
// const oneLevel = nested.flat(1);
// console.log("METHOD 1 — flat(1):      ", oneLevel);
// // [1, 2, [3, [4, [5]]]] — only the outermost nesting removed
//
// // METHOD 2: flat(Infinity) — removes ALL levels of nesting
// const fullyFlat = nested.flat(Infinity);
// console.log("METHOD 2 — flat(Infinity):", fullyFlat);
// // [1, 2, 3, 4, 5] — fully flattened
//
// // METHOD 3: Recursive — your own implementation
// function flattenDeep(arr) {
//   return arr.reduce((flat, item) => {
//     // If the item is an array, recursively flatten it and spread into accumulator
//     // If not, just push it directly
//     return flat.concat(Array.isArray(item) ? flattenDeep(item) : item);
//   }, []);
// }
//
// const recursive = flattenDeep(nested);
// console.log("METHOD 3 — flattenDeep(): ", recursive);
// // [1, 2, 3, 4, 5]
//
// // Verify all fully-flattened methods match
// const allMatch = JSON.stringify(fullyFlat) === JSON.stringify(recursive);
// console.log(`\n✅ Method 2 and 3 match: ${allMatch}`);
//
// // Test with more complex nested array
// console.log("\nComplex test:");
// console.log("  Input:           ", JSON.stringify(nested2));
// console.log("  flat(1):         ", JSON.stringify(nested2.flat(1)));
// console.log("  flat(Infinity):  ", JSON.stringify(nested2.flat(Infinity)));
// console.log("  flattenDeep():   ", JSON.stringify(flattenDeep(nested2)));
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ .flat(depth) — built-in flattening; depth 1 = one level, Infinity = all levels
// ✅ Array.isArray() — the correct way to check if a value is an array
// ✅ Recursive reduce — combining reduce() with recursion for deep traversal
// ✅ .concat() — unlike push(), concat() returns a new array (safe for reduce accumulators)
//
// 🔗 BUILDS ON: Exercise 40 — recursion; Exercise 30 — reduce
// 🚀 NEXT: Exercise 45 — The Quest Filter
