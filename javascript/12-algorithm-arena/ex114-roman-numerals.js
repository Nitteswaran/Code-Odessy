// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 114: The Roman Numeral Converter
// MODULE: Algorithm Arena | TOPIC: Greedy Algorithms
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your historical document app needs Roman numerals for elegant chapter
// headings. Converting to Roman numerals is a classic greedy algorithm:
// find the largest symbol that still fits into the remaining number, write
// it down, subtract its value — then repeat. Converting back requires
// recognising the special subtractive pairs like IV (4) and CM (900).
//
// 🎯 YOUR MISSION:
// 1) Build a lookup table:
//    [[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],
//     [50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']]
// 2) toRoman(num): while num > 0, find the largest fitting value,
//    append its symbol, subtract its value from num
// 3) fromRoman(str): walk each character; if current value < next value,
//    subtract it (subtractive pair), otherwise add it
// 4) Test: 1→"I", 4→"IV", 9→"IX", 1994→"MCMXCIV", 3999→"MMMCMXCIX"
// 5) Verify a round-trip: toRoman(fromRoman("MCMXCIV")) === "MCMXCIV"
//
// 💡 HINT: The lookup table already handles subtractive pairs (900=CM, etc.)
//    so toRoman just needs a simple greedy while-loop through the table.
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

// Lookup table ordered from largest to smallest value.
// Subtractive pairs (CM, CD, XC, XL, IX, IV) are included explicitly.
const ROMAN_TABLE = [
  [1000, 'M'],  [900, 'CM'], [500, 'D'],  [400, 'CD'],
  [100,  'C'],  [90,  'XC'], [50,  'L'],  [40,  'XL'],
  [10,   'X'],  [9,   'IX'], [5,   'V'],  [4,   'IV'],
  [1,    'I'],
];

// Reverse map for fromRoman: symbol → value
const ROMAN_VALUES = {
  I: 1, V: 5, X: 10, L: 50,
  C: 100, D: 500, M: 1000,
};

// --- Greedy conversion: integer → Roman string ---
function toRoman(num) {
  if (num < 1 || num > 3999) return 'Out of range (1–3999)';
  let result = '';

  for (const [value, symbol] of ROMAN_TABLE) {
    // Keep appending this symbol while num is still >= its value
    while (num >= value) {
      result += symbol;
      num -= value;
    }
  }

  return result;
}

// --- Reverse conversion: Roman string → integer ---
function fromRoman(str) {
  const s = str.toUpperCase();
  let total = 0;

  for (let i = 0; i < s.length; i++) {
    const current = ROMAN_VALUES[s[i]];
    const next    = ROMAN_VALUES[s[i + 1]];

    // Subtractive pair: current symbol is smaller than the next → subtract
    if (next && current < next) {
      total -= current;
    } else {
      total += current;
    }
  }

  return total;
}

// --- Test cases ---
const toRomanTests = [
  [1, 'I'], [4, 'IV'], [9, 'IX'], [14, 'XIV'],
  [40, 'XL'], [90, 'XC'], [400, 'CD'], [900, 'CM'],
  [1994, 'MCMXCIV'], [3999, 'MMMCMXCIX'],
];

console.log('toRoman tests:\n');
for (const [input, expected] of toRomanTests) {
  const result = toRoman(input);
  const icon = result === expected ? '✅' : '❌';
  console.log(`  ${icon} toRoman(${String(input).padStart(4)}) → "${result}" (expected "${expected}")`);
}

console.log('\nfromRoman tests:\n');
for (const [expected, input] of toRomanTests) {
  const result = fromRoman(input);
  const icon = result === expected ? '✅' : '❌';
  console.log(`  ${icon} fromRoman("${input.padEnd(10)}") → ${result} (expected ${expected})`);
}

// --- Round-trip verification ---
const roundTripInput = 'MCMXCIV';
const roundTrip = toRoman(fromRoman(roundTripInput));
console.log(`\nRound-trip: "${roundTripInput}" → ${fromRoman(roundTripInput)} → "${roundTrip}"`);
console.log(`Round-trip intact? ${roundTrip === roundTripInput ? '✅ Yes' : '❌ No'}`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Greedy algorithm — always pick the locally largest option; works here because
//    Roman numeral values are chosen so greedy is globally optimal
// ✅ Lookup tables — ordered arrays of [value, symbol] pairs encode domain rules cleanly
// ✅ Subtractive notation — IV, IX, XL, XC, CD, CM handled via the table in toRoman
//    and via current < next comparison in fromRoman
// ✅ Round-trip testing — converting back verifies both functions simultaneously
//
// 🔗 BUILDS ON: Exercise 113 — Anagram Detector (string manipulation)
// 🚀 NEXT: Exercise 115 — Balanced Brackets
