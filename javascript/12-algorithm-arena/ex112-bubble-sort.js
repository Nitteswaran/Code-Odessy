// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 112: The Bubble Sort
// MODULE: Algorithm Arena | TOPIC: Sorting Algorithms
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building a sorting visualizer for a CS classroom. Bubble sort works
// like arranging books by repeatedly walking the shelf and swapping any two
// neighbors that are out of order. Big values "bubble up" to the end, pass
// by pass, until the whole shelf is perfectly sorted.
// You want to show every pass AND prove how an early-exit optimization helps.
//
// 🎯 YOUR MISSION:
// 1) Start with arr = [64, 34, 25, 12, 22, 11, 90]
// 2) Outer loop: n passes; inner loop: compare each adjacent pair
// 3) Log the full array state after each complete pass
// 4) Count total comparisons and total swaps
// 5) Optimization: if a full pass makes zero swaps, the array is already
//    sorted — break early
// 6) Compare step counts: optimized vs non-optimized on a best-case input
//
// 💡 HINT: Use a temp variable to swap: temp = arr[i]; arr[i] = arr[i+1];
//    arr[i+1] = temp. Track a `swapped` boolean flag each pass.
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

// --- Basic Bubble Sort (no optimization) ---
function bubbleSortBasic(inputArr) {
  const arr = [...inputArr];         // don't mutate the original
  const n = arr.length;
  let comparisons = 0;
  let swaps = 0;

  for (let pass = 0; pass < n - 1; pass++) {
    for (let i = 0; i < n - 1 - pass; i++) {
      comparisons++;
      if (arr[i] > arr[i + 1]) {
        // Classic temp-variable swap
        const temp = arr[i];
        arr[i] = arr[i + 1];
        arr[i + 1] = temp;
        swaps++;
      }
    }
    console.log(`  Pass ${pass + 1}: [${arr.join(', ')}]`);
  }

  return { sorted: arr, comparisons, swaps };
}

// --- Optimized Bubble Sort (early exit when no swaps occurred) ---
function bubbleSortOptimized(inputArr) {
  const arr = [...inputArr];
  const n = arr.length;
  let comparisons = 0;
  let swaps = 0;
  let passes = 0;

  for (let pass = 0; pass < n - 1; pass++) {
    let swapped = false;             // reset flag at start of each pass
    passes++;

    for (let i = 0; i < n - 1 - pass; i++) {
      comparisons++;
      if (arr[i] > arr[i + 1]) {
        const temp = arr[i];
        arr[i] = arr[i + 1];
        arr[i + 1] = temp;
        swaps++;
        swapped = true;
      }
    }

    if (!swapped) {                  // no swaps this pass → already sorted!
      console.log(`  Early exit after pass ${passes} — array is sorted.`);
      break;
    }
  }

  return { sorted: arr, comparisons, swaps, passes };
}

// --- Run on the main unsorted array ---
const original = [64, 34, 25, 12, 22, 11, 90];
console.log('Original:', original);
console.log('\n── Basic Bubble Sort ──');
const basicResult = bubbleSortBasic(original);
console.log(`Sorted: [${basicResult.sorted.join(', ')}]`);
console.log(`Comparisons: ${basicResult.comparisons}, Swaps: ${basicResult.swaps}`);

console.log('\n── Optimized Bubble Sort ──');
const optResult = bubbleSortOptimized(original);
console.log(`Sorted: [${optResult.sorted.join(', ')}]`);
console.log(`Comparisons: ${optResult.comparisons}, Swaps: ${optResult.swaps}, Passes: ${optResult.passes}`);

// --- Best-case demonstration: already-sorted input ---
const alreadySorted = [1, 2, 3, 4, 5, 6, 7];
console.log('\n── Already-Sorted Input: Optimized vs Basic ──');
const alreadyBasic = bubbleSortBasic(alreadySorted);
const alreadyOpt   = bubbleSortOptimized(alreadySorted);
console.log(`Basic      → comparisons: ${alreadyBasic.comparisons}`);
console.log(`Optimized  → comparisons: ${alreadyOpt.comparisons} (exits after 1 pass!)`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Bubble sort O(n²) — nested loops produce quadratic comparisons
// ✅ Early-exit optimization — one boolean flag can turn O(n²) into O(n) best case
// ✅ Swap pattern — always use a temp variable (or destructuring) to swap values
// ✅ Array copying — spread [...arr] prevents mutating the original input
//
// 🔗 BUILDS ON: Exercise 111 — Binary Search (search before sort)
// 🚀 NEXT: Exercise 113 — Anagram Detector
