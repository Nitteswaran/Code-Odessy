// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 24: The Fibonacci Heist
// MODULE: Loop Factory | TOPIC: while loop, Accumulator Pattern
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// The Meridian Museum's state-of-the-art security system cycles through
// Fibonacci numbers as its vault unlock codes — the sequence that also appears
// in nautilus shells, sunflowers, and the arrangement of galaxies. The system
// rotates codes based on position in the sequence. Your job: generate the first
// 15 numbers so the team can predict the next code rotation window.
//
// 🎯 YOUR MISSION:
// 1) Use a while loop (not a for loop — practice the pattern!)
// 2) Start the sequence with [0, 1]
// 3) Each new number = sum of the two before it
// 4) Keep generating until you have exactly 15 numbers
// 5) Log: "🔢 Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377"
//
// 💡 HINT: Use two variables to track the "previous" and "current" number,
//    or index into the growing array. Look up "while loop JavaScript".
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
// const fibonacci = [0, 1]; // Start with the first two values
//
// // while loop: keep going as long as we have fewer than 15 numbers
// while (fibonacci.length < 15) {
//   const len = fibonacci.length;
//
//   // Next number = last number + second-to-last number
//   const next = fibonacci[len - 1] + fibonacci[len - 2];
//   fibonacci.push(next);
// }
//
// console.log(`🔢 Fibonacci sequence (first 15):`);
// console.log(`   ${fibonacci.join(", ")}`);
// // Output: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377
//
// console.log(`\n📊 Fun facts:`);
// console.log(`   Largest: ${fibonacci[fibonacci.length - 1]}`);
// console.log(`   Sum of all: ${fibonacci.reduce((a, b) => a + b, 0)}`);
//
// // BONUS: Alternative using two variables (more memory efficient)
// let a = 0, b = 1;
// const fib2 = [a, b];
// while (fib2.length < 15) {
//   [a, b] = [b, a + b]; // Destructuring swap — very clean!
//   fib2.push(b);
// }
// console.log(`\n🔄 Alternative method: ${fib2.join(", ")}`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ while loop — runs as long as a condition is true (great when you don't know iterations in advance)
// ✅ Accumulator array — building a sequence by reading from the array itself inside the loop
// ✅ Array.length - 1 / length - 2 — accessing the last and second-to-last elements
// ✅ Destructuring swap — [a, b] = [b, a + b] swaps values without a temp variable
//
// 🔗 BUILDS ON: Exercise 21 — accumulator pattern
// 🚀 NEXT: Exercise 25 — The Runaway Train
