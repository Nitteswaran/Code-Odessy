// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 113: The Anagram Detector
// MODULE: Algorithm Arena | TOPIC: String Algorithms
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your word puzzle game awards bonus points whenever a player finds an anagram
// — a word (or phrase) that uses exactly the same letters as another, just
// rearranged. "listen" and "silent" are anagrams. So are "debit card" and
// "bad credit" (ignoring spaces). You want three detection strategies so you
// can understand the trade-offs between them.
//
// 🎯 YOUR MISSION:
// 1) isAnagram_sort(a, b): clean both strings (lowercase, strip non-letters),
//    sort the characters, compare the resulting strings
// 2) isAnagram_freq(a, b): build a character-frequency map for each word,
//    then compare the two maps
// 3) Test both with: "listen"/"silent" ✅, "debit card"/"bad credit" ✅,
//    "hello"/"world" ❌
// 4) Handle case-insensitivity and ignore spaces and punctuation
//
// 💡 HINT: Clean a string with:
//    str.toLowerCase().replace(/[^a-z]/g, '')
//    Then .split('').sort().join('') to sort characters.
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

// Helper: strip everything except letters and lowercase
function clean(str) {
  return str.toLowerCase().replace(/[^a-z]/g, '');
}

// --- Method 1: Sort approach ---
// Clean both strings, sort their characters, compare.
// O(n log n) due to the sort step.
function isAnagram_sort(a, b) {
  const sortedA = clean(a).split('').sort().join('');
  const sortedB = clean(b).split('').sort().join('');
  return sortedA === sortedB;
}

// --- Method 2: Frequency map approach ---
// Build a {char: count} object for each word, then compare every entry.
// O(n) time — two passes through each string.
function isAnagram_freq(a, b) {
  const ca = clean(a);
  const cb = clean(b);

  // Early exit: different character counts means definitely not an anagram
  if (ca.length !== cb.length) return false;

  const freq = {};

  // Increment for each char in a, decrement for each char in b
  for (const ch of ca) freq[ch] = (freq[ch] || 0) + 1;
  for (const ch of cb) freq[ch] = (freq[ch] || 0) - 1;

  // All counts should be zero if the strings are anagrams
  return Object.values(freq).every(count => count === 0);
}

// --- Test cases ---
const tests = [
  { a: 'listen',     b: 'silent',     expected: true  },
  { a: 'debit card', b: 'bad credit', expected: true  },
  { a: 'hello',      b: 'world',      expected: false },
  { a: 'Astronomer', b: 'Moon starer',expected: true  },
  { a: 'abc',        b: 'ab',         expected: false },
];

console.log('Anagram Detection Results:\n');
console.log('  Test Pair                          Expected  Sort    Freq');
console.log('  ─────────────────────────────────────────────────────────');

for (const { a, b, expected } of tests) {
  const sortResult = isAnagram_sort(a, b);
  const freqResult = isAnagram_freq(a, b);
  const sortIcon = sortResult === expected ? '✅' : '❌';
  const freqIcon = freqResult === expected ? '✅' : '❌';
  const label = `"${a}" / "${b}"`.padEnd(35);
  console.log(`  ${label} ${String(expected).padEnd(9)} ${sortIcon}      ${freqIcon}`);
}

// --- Side-by-side algorithm comparison ---
console.log('\n── What each method looks like internally ──\n');
const wordA = 'listen';
const wordB = 'silent';
console.log(`Sort method:  "${clean(wordA)}" → "${clean(wordA).split('').sort().join('')}"`);
console.log(`              "${clean(wordB)}" → "${clean(wordB).split('').sort().join('')}"`);
console.log(`              Equal? ${clean(wordA).split('').sort().join('') === clean(wordB).split('').sort().join('')}`);

const freq = {};
for (const ch of clean(wordA)) freq[ch] = (freq[ch] || 0) + 1;
console.log(`\nFreq method:  char map of "${wordA}":`, freq);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Sort normalization — sorting characters turns anagram detection into equality
// ✅ Frequency maps — O(n) alternative that avoids the sort cost
// ✅ String cleaning — regex /[^a-z]/g strips non-letters cleanly
// ✅ Same goal, different trade-offs — O(n log n) vs O(n) for the same problem
//
// 🔗 BUILDS ON: Exercise 112 — Bubble Sort (sorting concepts)
// 🚀 NEXT: Exercise 114 — Roman Numeral Converter
