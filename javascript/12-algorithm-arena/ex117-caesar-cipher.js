// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 117: The Caesar Cipher
// MODULE: Algorithm Arena | TOPIC: ASCII & Frequency Analysis
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Julius Caesar sent secret military dispatches by shifting every letter
// three places forward in the alphabet (A→D, B→E, …, Z→C). His enemies
// couldn't read Latin AND didn't know the trick. Today any child with a
// frequency table can crack it in seconds. Build the full toolkit: encode,
// decode, and crack an unknown shift using letter-frequency analysis.
//
// 🎯 YOUR MISSION:
// 1) encode(text, shift): for each letter shift its char code by `shift`,
//    wrap within A–Z or a–z, preserve spaces and punctuation unchanged
// 2) decode(text, shift): re-use encode with a negative shift
// 3) crack(encoded): try all 26 possible shifts, score each decoded attempt
//    by counting common English letters (e, t, a, o, i, n, s, h, r),
//    return the highest-scoring decoded text
// 4) Test: encode("Hello World", 13) then decode it back
//
// 💡 HINT: Use char codes — 'A'.charCodeAt(0) is 65. For each letter:
//    ((charCode - base + shift + 26) % 26) + base
//    where base is 65 for uppercase, 97 for lowercase.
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

// Shift a single character by `shift` positions, staying within its case range.
function shiftChar(ch, shift) {
  const isUpper = ch >= 'A' && ch <= 'Z';
  const isLower = ch >= 'a' && ch <= 'z';

  if (!isUpper && !isLower) return ch;   // preserve spaces, digits, punctuation

  const base = isUpper ? 65 : 97;        // ASCII start of A or a
  const code = ch.charCodeAt(0);
  // +26 before % ensures we handle negative shifts without going negative
  const shifted = ((code - base + shift + 26) % 26) + base;
  return String.fromCharCode(shifted);
}

// --- Encode: apply shift to every character ---
function encode(text, shift) {
  return text.split('').map(ch => shiftChar(ch, shift)).join('');
}

// --- Decode: shift in the opposite direction ---
function decode(text, shift) {
  return encode(text, -shift);
}

// --- Crack: brute-force all 26 shifts, score by English letter frequency ---
const COMMON_ENGLISH = new Set('etaoinshr');   // top 9 most frequent English letters

function scoreEnglish(text) {
  const lower = text.toLowerCase();
  let score = 0;
  for (const ch of lower) {
    if (COMMON_ENGLISH.has(ch)) score++;
  }
  return score;
}

function crack(encoded) {
  let bestScore = -1;
  let bestText = '';
  let bestShift = 0;

  for (let shift = 0; shift < 26; shift++) {
    const attempt = decode(encoded, shift);
    const score = scoreEnglish(attempt);
    if (score > bestScore) {
      bestScore = score;
      bestText = attempt;
      bestShift = shift;
    }
  }

  return { decoded: bestText, shift: bestShift, score: bestScore };
}

// --- Tests ---
console.log('── Encode / Decode ──\n');

const original = 'Hello World';
const shift3    = encode(original, 3);
const shift13   = encode(original, 13);     // ROT-13
console.log(`Original:            "${original}"`);
console.log(`Encoded (shift  3):  "${shift3}"`);
console.log(`Decoded back:        "${decode(shift3, 3)}"`);
console.log(`Encoded (ROT-13):    "${shift13}"`);
console.log(`Decoded back:        "${decode(shift13, 13)}"`);
console.log(`ROT-13 twice = same: "${encode(shift13, 13)}"  (ROT-13 is self-inverse!)`);

// --- Crack test ---
console.log('\n── Cracking an Unknown Shift ──\n');
const secretMessage = encode('The quick brown fox jumps over the lazy dog', 7);
console.log(`Encoded (shift 7, unknown to us): "${secretMessage}"`);
const crackResult = crack(secretMessage);
console.log(`Cracked shift: ${crackResult.shift}`);
console.log(`Decoded:       "${crackResult.decoded}"`);
console.log(`Correct?       ${crackResult.shift === 7 ? '✅ Yes' : '❌ No'}`);

// --- Show all 26 attempts ---
console.log('\n── All 26 Brute-Force Attempts ──\n');
const short = encode('Secret', 5);
for (let s = 0; s < 26; s++) {
  const attempt = decode(short, s);
  const marker = s === 5 ? ' ← correct' : '';
  console.log(`  Shift ${String(s).padStart(2)}: "${attempt}"${marker}`);
}

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ ASCII / char codes — every character is a number; shift = add to that number
// ✅ Modulo wrapping — (n % 26) keeps the shift within the alphabet; +26 avoids negatives
// ✅ Frequency analysis — common letters reveal language patterns; scores the likely decoding
// ✅ Brute force with small key space — only 26 possibilities, so trying them all is fine
//
// 🔗 BUILDS ON: Exercise 113 — Anagram Detector (character frequency counting)
// 🚀 NEXT: Exercise 118 — Prime Sieve
