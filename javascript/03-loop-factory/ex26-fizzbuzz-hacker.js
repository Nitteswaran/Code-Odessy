// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 26: The FizzBuzz Hacker
// MODULE: Loop Factory | TOPIC: for loop, Modulo, Multiple Conditions
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// FizzBuzz is the legendary coding interview question used since the dawn of
// tech hiring. You're not here for the basic version though — you're the hacker
// who rewrote the rules. Your version: multiples of 3 → "Hack", multiples of
// 5 → "Zero", multiples of 15 → "HackZero", and as a bonus twist, if a number
// is also a multiple of 7, append "!" to whatever the result is.
//
// 🎯 YOUR MISSION:
// 1) Loop from 1 to 50
// 2) For each number, build the output string based on these rules:
//    - Multiple of 15 → "HackZero" (check this FIRST or it'll never match!)
//    - Multiple of 3 only → "Hack"
//    - Multiple of 5 only → "Zero"
//    - Otherwise → the number itself
// 3) If the number is ALSO a multiple of 7, append "!" to the result
// 4) Print each result
//
// 💡 HINT: The ORDER of your if-checks matters hugely here. Why must you check
//    divisible-by-15 before divisible-by-3? Think about it before reading the answer.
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
// console.log("🖥️  THE FIZZBUZZ HACKER — 1 to 50\n");
//
// for (let i = 1; i <= 50; i++) {
//   let result;
//
//   // CRITICAL: Check 15 FIRST — 15 is divisible by both 3 and 5
//   // If you check 3 first, multiples of 15 would just print "Hack" and stop there
//   if (i % 15 === 0) {
//     result = "HackZero";
//   } else if (i % 3 === 0) {
//     result = "Hack";
//   } else if (i % 5 === 0) {
//     result = "Zero";
//   } else {
//     result = String(i);
//   }
//
//   // Bonus twist: append "!" if also divisible by 7
//   if (i % 7 === 0) {
//     result += "!";
//   }
//
//   console.log(`${String(i).padStart(2)}: ${result}`);
// }
//
// // KEY INSIGHT: 15 is divisible by 3 AND 5, so checking 3 first would "catch"
// // multiples of 15 before the 15 check gets a chance. Always check the most
// // specific condition first in an if-else chain!
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Condition order matters — the first matching else-if wins; check specific cases first
// ✅ Two independent checks — the "!" rule uses a separate if (not else if) so it applies regardless
// ✅ Building a result string — assigning to a variable and then optionally appending to it
// ✅ % 15 trick — instead of (% 3 && % 5), you can check divisibility by the LCM directly
//
// 🔗 BUILDS ON: Exercise 21 — modulo operator
// 🚀 NEXT: Exercise 27 — The Pattern Printer
