// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 49: The Intersection Finder
// MODULE: Array Dungeons | TOPIC: filter(), includes(), Set, Set Operations
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your analytics team ran two events last month and collected attendance
// lists. Marketing wants four slices of the data: who attended BOTH
// events (loyal fans), who came to only Event A, who came to only Event B,
// and every unique attendee across both. That's four classic set operations,
// and JavaScript arrays handle all of them elegantly.
//
// 🎯 YOUR MISSION:
// 1) eventA = [1,2,3,4,5,7,8], eventB = [3,4,5,6,9,10] (user IDs)
// 2) intersection: IDs present in BOTH arrays (filter + includes)
// 3) onlyA: IDs in A but NOT in B (filter + !includes)
// 4) onlyB: IDs in B but NOT in A (same pattern on B)
// 5) union: ALL unique IDs combined (spread both into a Set)
// 6) Log each result with a count and label
//
// 💡 HINT: new Set([...a, ...b]) deduplicates automatically. Spread it
//    back with [...new Set(...)] to get a plain array.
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

const eventA = [1, 2, 3, 4, 5, 7, 8];
const eventB = [3, 4, 5, 6, 9, 10];

// ─── Intersection: IDs in A that also appear in B ──────────────────────
// filter keeps only items that pass the test;
// includes checks whether B contains that item
const intersection = eventA.filter(id => eventB.includes(id));

// ─── Only A: IDs in A that do NOT appear in B ──────────────────────────
const onlyA = eventA.filter(id => !eventB.includes(id));

// ─── Only B: IDs in B that do NOT appear in A ──────────────────────────
const onlyB = eventB.filter(id => !eventA.includes(id));

// ─── Union: every unique ID from either array ──────────────────────────
// Spread both arrays into one big array, then wrap in Set to deduplicate,
// then spread back out to get a sorted plain array
const union = [...new Set([...eventA, ...eventB])].sort((a, b) => a - b);

// ─── Output ────────────────────────────────────────────────────────────
console.log("=== Event Attendance Analysis ===\n");

console.log(`Event A attendees (${eventA.length}):       [${eventA}]`);
console.log(`Event B attendees (${eventB.length}):      [${eventB}]`);

console.log(`\n∩  Intersection — attended BOTH (${intersection.length}):   [${intersection}]`);
console.log(`A∖B Only Event A — missed B     (${onlyA.length}):  [${onlyA}]`);
console.log(`B∖A Only Event B — missed A     (${onlyB.length}): [${onlyB}]`);
console.log(`∪  Union — total unique          (${union.length}): [${union}]`);

// ─── Sanity check: onlyA + intersection + onlyB = union ────────────────
const reconstructed = [...onlyA, ...intersection, ...onlyB].sort((a, b) => a - b);
console.log(`\nSanity check (onlyA + both + onlyB = union): ${
  JSON.stringify(reconstructed) === JSON.stringify(union)
}`); // true

// ─── Bonus: using Set methods directly (ES2025 preview) ────────────────
// Modern environments support Set.prototype.intersection() etc.
// but filter + includes is universally supported and equally readable.
const setA = new Set(eventA);
const setB = new Set(eventB);
console.log("\nBonus — using Set for O(1) lookups (faster for large arrays):");
const fastIntersection = eventA.filter(id => setB.has(id));
console.log(`  Fast intersection: [${fastIntersection}]`);
// setB.has() is O(1); eventB.includes() is O(n) — matters at scale!

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ filter() + includes() for set operations — readable, concise way to
//    compute intersection and difference on plain arrays
// ✅ Set for deduplication — new Set([...a, ...b]) is the idiomatic union;
//    Sets guarantee uniqueness and Set.has() runs in O(1) vs includes() O(n)
// ✅ Spread for union — [...new Set([...a, ...b])] converts back to an array
//    after deduplication so you can use all the array methods on it
//
// 🔗 BUILDS ON: Exercise 48 — Missing Number (algorithmic thinking with arrays)
// 🚀 NEXT: Exercise 50 — The Chunk Splitter (slice() + pagination algorithm)
