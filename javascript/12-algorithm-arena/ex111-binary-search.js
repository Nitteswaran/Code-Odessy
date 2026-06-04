// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 111: The Binary Search
// MODULE: Algorithm Arena | TOPIC: Search Algorithms
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're the librarian of a vast archive — 1,000 books, sorted by number.
// A visitor asks for book #742. You could start at book #1 and check every
// single one (linear search), or you can open the middle, decide which half
// to look in, and keep halving until you find it (binary search).
// Both work. One is dramatically faster. Let's count the steps to prove it.
//
// 🎯 YOUR MISSION:
// 1) Create a sorted array of 1000 numbers (1–1000)
// 2) linearSearch(arr, target): loop from the start, count steps,
//    return { found, index, steps }
// 3) binarySearch(arr, target): cut the range in half each time, count steps,
//    return { found, index, steps }
// 4) Search for 742 using both functions
// 5) Log a comparison: "Linear: X steps vs Binary: Y steps"
//
// 💡 HINT: For binary search use left=0, right=arr.length-1,
//    mid=Math.floor((left+right)/2), then compare arr[mid] to target
//    and narrow the range each iteration.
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
// ────────────────────────────────────────────────────

// Build a sorted array [1, 2, 3, ..., 1000]
const library = Array.from({ length: 1000 }, (_, i) => i + 1);

// --- Linear Search: check every element from the beginning ---
function linearSearch(arr, target) {
  let steps = 0;
  for (let i = 0; i < arr.length; i++) {
    steps++;                          // count every comparison
    if (arr[i] === target) {
      return { found: true, index: i, steps };
    }
  }
  return { found: false, index: -1, steps };
}

// --- Binary Search: halve the remaining search space each step ---
function binarySearch(arr, target) {
  let left = 0;
  let right = arr.length - 1;
  let steps = 0;

  while (left <= right) {
    steps++;
    const mid = Math.floor((left + right) / 2);

    if (arr[mid] === target) {
      return { found: true, index: mid, steps };
    } else if (arr[mid] < target) {
      left = mid + 1;               // target is in the RIGHT half
    } else {
      right = mid - 1;              // target is in the LEFT half
    }
  }

  return { found: false, index: -1, steps };
}

// --- Run both searches for 742 ---
const TARGET = 742;
const linearResult = linearSearch(library, TARGET);
const binaryResult = binarySearch(library, TARGET);

console.log(`Searching for ${TARGET} in a 1000-element sorted array:\n`);
console.log(`Linear Search → found: ${linearResult.found}, index: ${linearResult.index}, steps: ${linearResult.steps}`);
console.log(`Binary Search → found: ${binaryResult.found}, index: ${binaryResult.index}, steps: ${binaryResult.steps}`);
console.log(`\nLinear: ${linearResult.steps} steps vs Binary: ${binaryResult.steps} steps`);
console.log(`Binary search is ${Math.round(linearResult.steps / binaryResult.steps)}x fewer comparisons!`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ O(n) linear time — worst case checks every element; 742 checks for item 742
// ✅ O(log n) binary time — each step eliminates half the remaining candidates
// ✅ Binary search requires sorted data — sorting is the price of fast searching
// ✅ log₂(1000) ≈ 10, so binary search needs at most 10 steps for 1000 items
//
// 🔗 BUILDS ON: Basic loops and arrays from the Loop Factory module
// 🚀 NEXT: Exercise 112 — Bubble Sort
