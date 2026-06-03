// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 28: The Number Reverser
// MODULE: Loop Factory | TOPIC: while loop, Math Operations (%, Math.floor)
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A cryptography module in a secure embedded device must reverse integers
// as part of its hash function. The device has no string library — only math.
// So you can't convert the number to a string and reverse it. You must reverse
// the digits purely through division and modulo: extracting the last digit,
// building a new number digit by digit. Constraints breed creativity.
//
// 🎯 YOUR MISSION:
// 1) Start with: number = 12345
// 2) Use a while loop with % and Math.floor() — no .toString(), no .split()!
// 3) Extract digits one by one from the right using % 10
// 4) Build the reversed number mathematically
// 5) Log: "🔄 12345 reversed = 54321"
//
// 💡 HINT: number % 10 gives the last digit. Math.floor(number / 10) removes it.
//    To build the reversed number: reversed = reversed * 10 + lastDigit.
//    Real engineers look things up — that's not cheating.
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
// function reverseNumber(original) {
//   let num = original; // we'll destroy this copy digit by digit
//   let reversed = 0;
//
//   console.log(`\n📍 Reversing: ${original}`);
//   console.log("─".repeat(30));
//
//   while (num > 0) {
//     const lastDigit = num % 10;         // Extract the last digit
//     reversed = reversed * 10 + lastDigit; // Shift left and add digit
//     num = Math.floor(num / 10);         // Remove the last digit
//
//     console.log(`   digit=${lastDigit}, reversed so far=${reversed}, remaining=${num}`);
//   }
//
//   console.log(`🔄 ${original} reversed = ${reversed}`);
//   return reversed;
// }
//
// reverseNumber(12345);
// // Trace:
// // digit=5, reversed=5,    remaining=1234
// // digit=4, reversed=54,   remaining=123
// // digit=3, reversed=543,  remaining=12
// // digit=2, reversed=5432, remaining=1
// // digit=1, reversed=54321, remaining=0
// // → 12345 reversed = 54321
//
// reverseNumber(100);   // 001 → 1 (leading zeros collapse — this is math, not strings!)
// reverseNumber(9876);  // 6789
//
// // BONUS: The string version for comparison
// function reverseNumberString(n) {
//   return parseInt(String(n).split("").reverse().join(""));
// }
// console.log(`\n🆚 String method: ${reverseNumberString(12345)}`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ % 10 — extracts the last digit of any integer
// ✅ Math.floor(n / 10) — removes the last digit (integer division)
// ✅ reversed * 10 + digit — the "shift and add" pattern for building numbers
// ✅ while (num > 0) — naturally terminates when all digits are consumed
//
// 🔗 BUILDS ON: Exercise 24-25 — while loop patterns
// 🚀 NEXT: Exercise 29 — The Vowel Counter
