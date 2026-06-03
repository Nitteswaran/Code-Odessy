// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 43: The Duplicate Remover
// MODULE: Array Dungeons | TOPIC: Set, filter(), indexOf()
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// ShopStream's product tagging system pulls tags from 5 different sources —
// suppliers, curators, the AI tagger, user submissions, and legacy imports.
// Every source adds its own tags, and the result is a chaos of duplicates.
// Before displaying tags on any product page, your deduplicator must clean
// the array using two different methods so the team can compare approaches.
//
// 🎯 YOUR MISSION:
// 1) Start with a tag array containing many duplicates
// 2) Method 1: Remove duplicates using Set — [...new Set(arr)]
// 3) Method 2: Remove duplicates using filter() + indexOf()
// 4) Verify both methods produce the same result
// 5) Add a function that also counts and reports how many duplicates were removed
//
// 💡 HINT: A Set automatically stores only unique values. Spreading it back into
//    an array with [...set] converts it. Look up "JavaScript Set".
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
// const tags = [
//   "electronics", "sale", "wireless", "electronics", "bluetooth",
//   "sale", "portable", "wireless", "tech", "bluetooth", "electronics",
//   "headphones", "tech", "sale", "portable", "premium", "wireless",
// ];
//
// // METHOD 1: Set — the modern, concise approach
// // Set stores only unique values; spread converts it back to array
// function dedupeWithSet(arr) {
//   return [...new Set(arr)];
// }
//
// // METHOD 2: filter + indexOf — the classic approach (works in older environments)
// // indexOf returns the FIRST index of an item. If the current index equals
// // the first index, this is the first occurrence → keep it.
// function dedupeWithFilter(arr) {
//   return arr.filter((item, index) => arr.indexOf(item) === index);
// }
//
// // BONUS: Stats report
// function dedupeWithStats(arr) {
//   const unique = [...new Set(arr)];
//   const removed = arr.length - unique.length;
//   return {
//     unique,
//     originalCount: arr.length,
//     uniqueCount: unique.length,
//     duplicatesRemoved: removed,
//   };
// }
//
// const method1 = dedupeWithSet(tags);
// const method2 = dedupeWithFilter(tags);
// const stats   = dedupeWithStats(tags);
//
// console.log("🏷️  DUPLICATE REMOVER");
// console.log("─".repeat(40));
// console.log(`Original (${tags.length}): [${tags.join(", ")}]`);
// console.log(`\nMethod 1 — Set    (${method1.length}): [${method1.join(", ")}]`);
// console.log(`Method 2 — filter (${method2.length}): [${method2.join(", ")}]`);
// console.log(`\nSame result? ${JSON.stringify(method1) === JSON.stringify(method2) ? "✅ Yes" : "❌ No"}`);
// console.log(`\n📊 Stats: ${stats.duplicatesRemoved} duplicates removed (${stats.originalCount} → ${stats.uniqueCount})`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Set — a built-in collection that only stores unique values (no duplicates allowed)
// ✅ [...new Set(arr)] — the one-liner deduplication trick every JS dev should know
// ✅ filter() + indexOf() — the manual approach: keep item only if this is its first occurrence
// ✅ Performance note — Set is O(n); filter+indexOf is O(n²) — Set wins for large arrays
//
// 🔗 BUILDS ON: Exercise 41-42 — arrays and copying
// 🚀 NEXT: Exercise 44 — The Flatlist Builder
