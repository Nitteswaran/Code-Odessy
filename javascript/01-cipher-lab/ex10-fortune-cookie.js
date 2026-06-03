// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 10: The Fortune Cookie
// MODULE: Cipher Lab | TOPIC: Arrays, Math.random(), Template Literals
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building a digital fortune cookie app for a chain of pan-Asian
// restaurants. Every time a customer finishes their meal and opens the app,
// it picks a random fortune from your collection and displays it with their
// name in glowing neon letters. The fortunes must be wise, mysterious, and
// occasionally baffling — just like the real thing.
//
// 🎯 YOUR MISSION:
// 1) Create an array of at least 5 unique, creative fortunes (be inventive!)
// 2) Pick a random one using Math.random() and Math.floor()
// 3) Declare a name variable (any name)
// 4) Log: "🥠 [Name], your fortune: [fortune]"
//
// 💡 HINT: To pick a random index from an array, the formula is:
//    Math.floor(Math.random() * array.length)
//    Math.random() gives 0 to 0.999..., multiplied by length gives 0 to length-1.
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
// const fortunes = [
//   "A rolling stone gathers no moss, but it does get great cardio.",
//   "The wisest duck is the one who knows when not to quack.",
//   "Your Wi-Fi password will be overheard by exactly one wrong person.",
//   "Great fortune awaits — but first, have you tried turning it off and on again?",
//   "The ancient ones say: never microwave fish in a shared office.",
//   "Something unexpected will happen. (It always does.)",
//   "You will find money in an old coat pocket. It will not be enough.",
// ];
//
// const name = "Taylor";
//
// // Math.random() → 0.0 to 0.999...
// // * fortunes.length → 0.0 to 6.999...
// // Math.floor() → 0 to 6 (valid indices)
// const randomIndex = Math.floor(Math.random() * fortunes.length);
// const fortune = fortunes[randomIndex];
//
// console.log(`🥠 ${name}, your fortune:`);
// console.log(`   "${fortune}"`);
//
// // Run the file multiple times — you'll get different fortunes!
// // (Unless you're incredibly unlucky and get the same one twice.)
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Arrays — ordered collections, accessed by zero-based index
// ✅ Math.random() — returns a pseudo-random float between 0 (inclusive) and 1 (exclusive)
// ✅ Math.floor() — rounds down to nearest integer, making random index safe
// ✅ Random selection pattern — Math.floor(Math.random() * arr.length) is a fundamental idiom
//
// 🔗 BUILDS ON: Exercise 01-09 — all Cipher Lab concepts
// 🚀 NEXT: Exercise 11 — The Club Bouncer (Module 02: Logic Gates)
