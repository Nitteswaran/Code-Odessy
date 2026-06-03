// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 50: The Chunk Splitter
// MODULE: Array Dungeons | TOPIC: Algorithm, slice(), while loop
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your new messaging app is blowing up — the inbox has thousands of
// messages and loading them all at once crashes low-end phones.
// You need a paginator: split any array into fixed-size pages and
// return the right page plus metadata so the UI can render nav buttons
// and a "Page 2 of 7" label.
//
// 🎯 YOUR MISSION:
// 1) Write chunk(array, size) → returns an array of arrays, each of
//    length `size` (last chunk may be smaller)
// 2) Test: chunk([1..10], 3) should give [[1,2,3],[4,5,6],[7,8,9],[10]]
// 3) Write paginate(array, pageSize, pageNum) that returns:
//    {data, currentPage, totalPages, totalItems, hasNext, hasPrev}
// 4) Test paginate with 15 items, pageSize=5, requesting page 2
// 5) Verify hasNext and hasPrev are correct booleans
//
// 💡 HINT: slice(start, end) is non-destructive and handles out-of-bounds
//    end values gracefully — slice(7, 999) on a 10-item array just gives
//    items 7-9 without throwing.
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

// ─── chunk(array, size) ────────────────────────────────────────────────
// Walk through the array in steps of `size`, slicing out each page.
// while loop is clearest here — we keep going until i reaches the end.
function chunk(array, size) {
  const result = [];
  let i = 0;
  while (i < array.length) {
    result.push(array.slice(i, i + size)); // slice is end-exclusive, safe OOB
    i += size;                             // advance by one full page
  }
  return result;
}

// ─── Test chunk ────────────────────────────────────────────────────────
const tenItems = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const chunked  = chunk(tenItems, 3);

console.log("=== chunk([1..10], 3) ===");
chunked.forEach((page, i) => console.log(`  Chunk ${i}: [${page}]`));
// Expected:
//   Chunk 0: [1,2,3]
//   Chunk 1: [4,5,6]
//   Chunk 2: [7,8,9]
//   Chunk 3: [10]

// ─── paginate(array, pageSize, pageNum) ────────────────────────────────
// pageNum is 1-indexed (page 1 = first page) — more human-friendly.
function paginate(array, pageSize, pageNum) {
  const totalItems = array.length;
  const totalPages = Math.ceil(totalItems / pageSize); // always round UP

  // Clamp pageNum to valid range so bad input doesn't return empty data silently
  const safePage = Math.max(1, Math.min(pageNum, totalPages));

  const startIndex = (safePage - 1) * pageSize; // convert to 0-based
  const data = array.slice(startIndex, startIndex + pageSize);

  return {
    data,
    currentPage: safePage,
    totalPages,
    totalItems,
    hasNext: safePage < totalPages,  // true if there's a page after this one
    hasPrev: safePage > 1,           // true if there's a page before this one
  };
}

// ─── Test paginate ──────────────────────────────────────────────────────
const messages = Array.from({ length: 15 }, (_, i) => `Message #${i + 1}`);

console.log("\n=== Paginate 15 items, pageSize=5, requesting page 2 ===");
const page2 = paginate(messages, 5, 2);
console.log(`  Data:        [${page2.data}]`);
console.log(`  Page:        ${page2.currentPage} of ${page2.totalPages}`);
console.log(`  Total items: ${page2.totalItems}`);
console.log(`  hasPrev:     ${page2.hasPrev}`);  // true  (page 1 exists)
console.log(`  hasNext:     ${page2.hasNext}`);  // true  (page 3 exists)

// Edge cases
console.log("\n=== Edge: first page ===");
const page1 = paginate(messages, 5, 1);
console.log(`  hasPrev: ${page1.hasPrev} | hasNext: ${page1.hasNext}`); // false | true

console.log("\n=== Edge: last page ===");
const page3 = paginate(messages, 5, 3);
console.log(`  hasPrev: ${page3.hasPrev} | hasNext: ${page3.hasNext}`); // true | false

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ slice(start, end) — non-destructive, end-exclusive, and gracefully
//    handles out-of-bounds end values; the engine of every paginator
// ✅ while loop accumulator — stepping through an array with an index variable
//    is the clearest pattern when stride length matters
// ✅ Math.ceil() for page count — integer division always rounds down, so
//    you need Math.ceil to account for the last partial page
//
// 🔗 BUILDS ON: Exercise 49 — Intersection Finder (filter + Set operations)
// 🚀 NEXT: Exercise 51 — The Character Builder (objects, methods, `this`)
