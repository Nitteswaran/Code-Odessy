// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 09: The Emoji Cipher
// MODULE: Cipher Lab | TOPIC: String Replace, Object Lookup
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your underground resistance group communicates through social media —
// but the surveillance algorithms flag certain words. Your solution:
// a cipher that swaps dangerous words for innocent-looking emojis.
// The lookup table is your codebook. Outsiders see emojis. You see orders.
//
// 🎯 YOUR MISSION:
// 1) Create a cipher object: { fire: "🔥", water: "💧", star: "⭐", bomb: "💣" }
// 2) Input sentence: "The fire was near the water and a star fell like a bomb"
// 3) Split the sentence into words, replace each matching word, rejoin
// 4) Log the encoded message
//
// 💡 HINT: Split by space, use .map() on the word array. For each word, check if
//    cipher[word] exists — if so use the emoji, otherwise keep the original word.
//    The ternary operator (condition ? a : b) is handy here.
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
// const cipher = {
//   fire: "🔥",
//   water: "💧",
//   star: "⭐",
//   bomb: "💣",
// };
//
// const sentence = "The fire was near the water and a star fell like a bomb";
//
// // Split into words → map each word → rejoin
// const encoded = sentence
//   .split(" ")
//   .map(word => {
//     // cipher[word] looks up lowercase version
//     // Ternary: if the lookup exists, use emoji, otherwise keep original word
//     return cipher[word.toLowerCase()] ? cipher[word.toLowerCase()] : word;
//   })
//   .join(" ");
//
// console.log("🔒 Original:", sentence);
// console.log("🔓 Encoded: ", encoded);
// // Output: 🔓 Encoded:  The 🔥 was near the 💧 and a ⭐ fell like a 💣
//
// // BONUS: Cleaner with nullish coalescing
// const encoded2 = sentence
//   .split(" ")
//   .map(word => cipher[word.toLowerCase()] ?? word)
//   .join(" ");
// console.log("🔓 Encoded2:", encoded2);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Object lookup — cipher[word] returns the value for that key, or undefined
// ✅ Ternary operator — condition ? valueIfTrue : valueIfFalse (inline if/else)
// ✅ .split(" ").map().join(" ") — the word-level transformation pipeline
// ✅ Nullish coalescing ?? — returns right side if left side is null/undefined
//
// 🔗 BUILDS ON: Exercise 07 — object as lookup map
// 🚀 NEXT: Exercise 10 — The Fortune Cookie
