// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 48: The Missing Number
// MODULE: Array Dungeons | TOPIC: Mathematical Algorithm, reduce()
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A cosmic database corruption struck the server at midnight.
// A sequential table of IDs from 1 to 100 had exactly one entry
// silently deleted. Scanning every row for gaps would take O(n²).
// Two elegant O(n) tricks — Gauss's sum formula and the XOR bit
// trick — can pinpoint the missing number in a single sweep.
//
// 🎯 YOUR MISSION:
// 1) Generate a complete array [1, 2, 3, ..., 100], then remove
//    the element at index 41 (which is the number 42)
// 2) Method 1 — Math: expected sum is n*(n+1)/2; subtract the actual
//    sum using reduce() to find the gap
// 3) Method 2 — XOR: XOR all numbers 1..100, then XOR all array
//    elements; the unpaired number is the missing one
// 4) Both methods must print 42
// 5) Add comments explaining WHY each method works
//
// 💡 HINT: XOR is its own inverse — a ^ a = 0, a ^ 0 = a. So XOR-ing
//    a number twice cancels it out, leaving only the unpaired one.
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

const n = 100;

// Build [1, 2, 3, ..., 100]
// Array.from({length: n}, (_, i) => i + 1) creates [1..100]
const fullArray = Array.from({ length: n }, (_, i) => i + 1);

// Remove the element at index 41 → removes the NUMBER 42 (since array is 0-indexed)
const corruptedArray = [...fullArray];
corruptedArray.splice(41, 1);

console.log(`Array length after corruption: ${corruptedArray.length}`); // 99
console.log(`First few: [${corruptedArray.slice(0, 5)}]`);              // [1,2,3,4,5]
console.log(`Around the gap: [${corruptedArray.slice(39, 44)}]`);       // [40,41,43,44,45]

// ─── METHOD 1: Gauss Sum Formula ───────────────────────────────────────
// The sum of integers 1..n = n*(n+1)/2  (Gauss's trick from age 9!)
// If one number is missing, the actual sum will be LESS by exactly that number.
// Missing number = expected sum - actual sum
const expectedSum = (n * (n + 1)) / 2;                          // 5050
const actualSum   = corruptedArray.reduce((acc, val) => acc + val, 0); // 5008
const missingByMath = expectedSum - actualSum;

console.log("\n=== Method 1: Gauss Sum ===");
console.log(`  Expected sum (1..${n}): ${expectedSum}`);
console.log(`  Actual sum of array:   ${actualSum}`);
console.log(`  Missing number:        ${missingByMath}`); // 42

// ─── METHOD 2: XOR Bit Trick ───────────────────────────────────────────
// Key insight: a ^ a = 0 (same number XOR'd twice cancels out)
//              a ^ 0 = a (XOR with zero is identity)
// Strategy: XOR all numbers 1..100, then XOR every element in our array.
// Every number that IS present appears twice total → cancels to 0.
// The missing number appears only once → survives as the final result.
let xorFull  = 0;
for (let i = 1; i <= n; i++) xorFull ^= i;            // XOR all 1..100

let xorArray = corruptedArray.reduce((acc, val) => acc ^ val, 0); // XOR array

const missingByXOR = xorFull ^ xorArray;               // leftover = missing

console.log("\n=== Method 2: XOR Bit Trick ===");
console.log(`  XOR of 1..${n}:         ${xorFull}`);
console.log(`  XOR of array elements: ${xorArray}`);
console.log(`  Missing number:        ${missingByXOR}`); // 42

// ─── Verification ──────────────────────────────────────────────────────
console.log("\n=== Verification ===");
console.log(`  Both methods agree: ${missingByMath === missingByXOR}`); // true
console.log(`  Correct answer:     ${missingByMath === 42}`);           // true

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Gauss sum formula n*(n+1)/2 — an O(1) way to compute the expected
//    sum without looping; subtracting actual sum pinpoints the gap in O(n)
// ✅ XOR trick — XOR is self-inverse (a^a=0), so pairing all 1..n with
//    all array elements cancels every present number, leaving the missing one
// ✅ reduce() for sum — corruptedArray.reduce((acc,val) => acc+val, 0)
//    is the idiomatic way to sum an array; the 0 is a critical initial value
//
// 🔗 BUILDS ON: Exercise 47 — Name Formatter (map() + sort() pipeline)
// 🚀 NEXT: Exercise 49 — The Intersection Finder (set operations with filter/Set)
