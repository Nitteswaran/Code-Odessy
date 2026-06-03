// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 02: The Secret Handshake
// MODULE: Cipher Lab | TOPIC: String Concatenation & Methods
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Two rebel agents need to verify each other's identity in the field.
// The handshake code is formed by combining two secret words — but only
// after transforming them: the first word reversed, then a dash, then
// the second word in ALL CAPS. Get it wrong and the mission is blown.
//
// 🎯 YOUR MISSION:
// 1) Declare two variables: wordOne = "thunder" and wordTwo = "wolf"
// 2) Reverse wordOne using split(), reverse(), and join()
// 3) Uppercase wordTwo using toUpperCase()
// 4) Combine them with a "-" in between
// 5) console.log: "🤝 Handshake code: REDNUHT-WOLF"
//
// 💡 HINT: Look up "JavaScript split reverse join" — strings aren't directly reversible,
//    but arrays are. Real engineers look things up — that's not cheating.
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
// const wordOne = "thunder";
// const wordTwo = "wolf";
//
// // Step 1: Reverse wordOne
// // split("") turns "thunder" into ["t","h","u","n","d","e","r"]
// // reverse() flips the array: ["r","e","d","n","u","h","t"]
// // join("") merges it back: "rednuht"
// const reversedOne = wordOne.split("").reverse().join("");
//
// // Step 2: Uppercase wordTwo
// const upperedTwo = wordTwo.toUpperCase();
//
// // Step 3: Combine with a dash
// const handshake = reversedOne + "-" + upperedTwo;
//
// console.log(`🤝 Handshake code: ${handshake}`);
// // Output: 🤝 Handshake code: REDNUHT-WOLF
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ .split("") — converts a string into an array of individual characters
// ✅ .reverse() — reverses an array in place
// ✅ .join("") — collapses an array back into a string (separator goes in the quotes)
// ✅ .toUpperCase() — returns a new uppercase string (strings are immutable!)
// ✅ String concatenation — combining strings with + or template literals
//
// 🔗 BUILDS ON: Exercise 01 — Variables & template literals
// 🚀 NEXT: Exercise 03 — The Codename Generator
