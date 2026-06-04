// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 119: The Longest Palindrome
// MODULE: Algorithm Arena | TOPIC: Expand-Around-Center
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A DNA analysis tool scans gene sequences for palindromic patterns —
// regions that read the same forwards and backwards — which act as
// recognition sites for restriction enzymes. Finding the longest such
// region is a classic string problem. The expand-around-center technique
// is elegant: treat each position (and gap between positions) as a potential
// center, then grow outward as long as the characters match.
//
// 🎯 YOUR MISSION:
// 1) expandAroundCenter(s, left, right): move outward while characters
//    match, return the length of the palindrome found
// 2) longestPalindrome(s): for each index i, try two expansions:
//    - odd-length:  center at (i, i)
//    - even-length: center at (i, i+1)
//    Track the longest palindrome's start and length, return the substring
// 3) Test: "babad"→"bab", "cbbd"→"bb", "racecar"→"racecar", "abacaba"→"abacaba"
//
// 💡 HINT: After expandAroundCenter returns a length `len`, the palindrome
//    starts at index  i - Math.floor((len - 1) / 2)
//    For odd length 5 centered at i=3: start = 3 - 2 = 1.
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

// Expand outward from (left, right) while characters match.
// Returns the length of the palindrome found.
function expandAroundCenter(s, left, right) {
  while (left >= 0 && right < s.length && s[left] === s[right]) {
    left--;
    right++;
  }
  // After the loop, left and right have moved one step too far
  // so the palindrome length is (right - 1) - (left + 1) + 1 = right - left - 1
  return right - left - 1;
}

// Find and return the longest palindromic substring.
function longestPalindrome(s) {
  if (s.length === 0) return '';

  let maxStart = 0;
  let maxLen   = 1;          // every single character is a palindrome of length 1

  for (let i = 0; i < s.length; i++) {
    // --- Odd-length palindromes: single center character (i, i) ---
    const oddLen = expandAroundCenter(s, i, i);

    // --- Even-length palindromes: center between i and i+1 ---
    const evenLen = expandAroundCenter(s, i, i + 1);

    // Update if we found a longer palindrome
    if (oddLen > maxLen) {
      maxLen   = oddLen;
      maxStart = i - Math.floor((oddLen - 1) / 2);
    }
    if (evenLen > maxLen) {
      maxLen   = evenLen;
      maxStart = i - Math.floor(evenLen / 2) + 1;
    }
  }

  return s.substring(maxStart, maxStart + maxLen);
}

// Helper to verify a result is actually a palindrome
function isPalindrome(str) {
  return str === str.split('').reverse().join('');
}

// --- Test suite ---
const tests = [
  { input: 'babad',    expected: 'bab'     },   // "aba" also valid; we return first
  { input: 'cbbd',     expected: 'bb'      },
  { input: 'racecar',  expected: 'racecar' },
  { input: 'abacaba',  expected: 'abacaba' },
  { input: 'a',        expected: 'a'       },
  { input: 'ac',       expected: 'a'       },
  { input: 'aacabdkacaa', expected: 'aca'  },
  { input: 'noon',     expected: 'noon'    },
];

console.log('Longest Palindromic Substring:\n');
for (const { input, expected } of tests) {
  const result = longestPalindrome(input);
  // Accept any palindrome of the same length as the expected (some inputs have ties)
  const correctLength = result.length === expected.length;
  const actuallyPalindrome = isPalindrome(result);
  const icon = correctLength && actuallyPalindrome ? '✅' : '❌';
  console.log(`  ${icon} "${input.padEnd(12)}" → "${result}" (length ${result.length})`);
}

// --- Visualise the expand-around-center process ---
console.log('\n── Expansion Trace for "racecar" ──\n');
const demo = 'racecar';
for (let i = 0; i < demo.length; i++) {
  const oddLen  = expandAroundCenter(demo, i, i);
  const evenLen = expandAroundCenter(demo, i, i + 1);
  console.log(`  Center i=${i} ('${demo[i]}'): odd-len=${oddLen}, even-len=${evenLen}`);
}
console.log(`\n  Longest found: "${longestPalindrome(demo)}"`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Expand-around-center — O(n²) technique, cleaner than the O(n) Manacher's algorithm
// ✅ Odd vs even length palindromes — require separate center seeds (i,i) vs (i,i+1)
// ✅ Index arithmetic — carefully derive the substring start from the center index and length
// ✅ substring(start, end) — JavaScript extracts from start up to (but not including) end
//
// 🔗 BUILDS ON: Exercise 113 — Anagram Detector (string manipulation)
// 🚀 NEXT: Exercise 120 — Coin Change
