// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 116: The Two Sum
// MODULE: Algorithm Arena | TOPIC: Hash Maps & Time Complexity
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A fraud detection team scans millions of transactions looking for pairs
// that sum to a suspicious target amount. Running a brute-force nested loop
// over millions of records would take hours. A single-pass hash map solution
// finishes in milliseconds. This exercise makes you feel that difference.
//
// 🎯 YOUR MISSION:
// 1) bruteForce(nums, target): nested loops, return [i, j] when
//    nums[i] + nums[j] === target (don't use the same index twice)
// 2) hashMap(nums, target): one pass — for each num, check if (target - num)
//    is already in a Map; if yes return indices; if no, store num → index
// 3) Test: [2, 7, 11, 15], target=9 → [0, 1]
// 4) Generate a large array (10 000 numbers), time both methods,
//    and show the speed difference
//
// 💡 HINT: In the hash map approach, the "complement" is (target - nums[i]).
//    Check if the Map already has that complement before adding nums[i].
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

// --- O(n²) Brute Force: check every pair ---
function bruteForce(nums, target) {
  for (let i = 0; i < nums.length; i++) {
    for (let j = i + 1; j < nums.length; j++) {   // j starts at i+1 → no duplicates
      if (nums[i] + nums[j] === target) {
        return [i, j];
      }
    }
  }
  return null; // no pair found
}

// --- O(n) Hash Map: one pass with complement lookup ---
function hashMap(nums, target) {
  const seen = new Map();             // value → index

  for (let i = 0; i < nums.length; i++) {
    const complement = target - nums[i];

    if (seen.has(complement)) {
      // We've already passed the number that pairs with nums[i]
      return [seen.get(complement), i];
    }

    // Haven't found the complement yet — remember this number for later
    seen.set(nums[i], i);
  }

  return null;
}

// --- Basic correctness tests ---
const basicTests = [
  { nums: [2, 7, 11, 15], target: 9,  expected: [0, 1] },
  { nums: [3, 2, 4],      target: 6,  expected: [1, 2] },
  { nums: [3, 3],          target: 6,  expected: [0, 1] },
  { nums: [1, 5, 3, 2],   target: 4,  expected: [2, 3] },
];

console.log('Correctness Tests:\n');
for (const { nums, target, expected } of basicTests) {
  const bf = bruteForce(nums, target);
  const hm = hashMap(nums, target);
  const bfOk = JSON.stringify(bf) === JSON.stringify(expected);
  const hmOk = JSON.stringify(hm) === JSON.stringify(expected);
  console.log(`  nums=[${nums}], target=${target}`);
  console.log(`    Brute Force: [${bf}] ${bfOk ? '✅' : '❌'}  |  Hash Map: [${hm}] ${hmOk ? '✅' : '❌'}`);
}

// --- Performance comparison on a large array ---
const SIZE = 10_000;
// Build array of random integers; plant a known pair near the end (worst case)
const largeArray = Array.from({ length: SIZE }, () => Math.floor(Math.random() * 1_000_000));
largeArray[SIZE - 2] = 123456;
largeArray[SIZE - 1] = 654321;
const largeTarget = 123456 + 654321;

console.log(`\nPerformance Test (${SIZE.toLocaleString()} elements, answer near the end):\n`);

const t0 = performance.now();
const bfResult = bruteForce(largeArray, largeTarget);
const t1 = performance.now();
const hmResult = hashMap(largeArray, largeTarget);
const t2 = performance.now();

const bfTime = (t1 - t0).toFixed(2);
const hmTime = (t2 - t1).toFixed(2);

console.log(`  Brute Force  → indices [${bfResult}]  time: ${bfTime} ms`);
console.log(`  Hash Map     → indices [${hmResult}]  time: ${hmTime} ms`);
console.log(`  Speedup: ~${Math.round((t1 - t0) / Math.max(t2 - t1, 0.001))}x faster with hash map`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ O(n²) vs O(n) — the hash map trades memory for a dramatic time saving
// ✅ Complement pattern — "what value do I NEED?" is often the key insight
// ✅ Map for O(1) lookup — JavaScript's Map gives constant-time has/get/set
// ✅ performance.now() — high-resolution timer for benchmarking in the browser/Node
//
// 🔗 BUILDS ON: Exercise 115 — Balanced Brackets (hash maps for fast lookup)
// 🚀 NEXT: Exercise 117 — Caesar Cipher
