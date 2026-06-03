// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 08: The Username Builder
// MODULE: Cipher Lab | TOPIC: String Combination & Type Conversion
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the registration system for NovaBurst, a new competitive
// gaming platform with millions of signups expected on launch day. To keep
// things fair, usernames are auto-generated from user data — no one gets
// to pick their own. The formula: first initial + last name + birth year,
// all lowercase, no spaces. Welcome to the leaderboard.
//
// 🎯 YOUR MISSION:
// 1) Declare: firstName = "Marcus", lastName = "Rivera", birthYear = 1998
// 2) Extract the first letter of firstName (index 0)
// 3) Combine: firstInitial + lastName + birthYear into one string
// 4) Convert the whole thing to lowercase
// 5) Log: "🎮 Your username: mrivera1998"
//
// 💡 HINT: In JavaScript, adding a number to a string converts the number to a string
//    automatically — this is called "type coercion". Try it!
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
// const firstName = "Marcus";
// const lastName = "Rivera";
// const birthYear = 1998; // this is a number, not a string
//
// // String indexing with [0] gets the first character
// const firstInitial = firstName[0]; // "M"
//
// // When you concatenate a string + number, JS converts the number to string
// // "M" + "Rivera" + 1998 → "MRivera1998"
// // .toLowerCase() → "mrivera1998"
// const username = (firstInitial + lastName + birthYear).toLowerCase();
//
// console.log(`🎮 Your username: ${username}`);
// // Output: 🎮 Your username: mrivera1998
//
// // BONUS: What if there are duplicate usernames? Add a random suffix!
// const uniqueUsername = username + Math.floor(Math.random() * 100);
// console.log(`🎮 Unique username: ${uniqueUsername}`);
//
// // NOTE: birthYear.toString() explicitly converts — same result, more clear
// const explicitUsername = (firstInitial + lastName + birthYear.toString()).toLowerCase();
// console.log(`Same result: ${explicitUsername}`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ String indexing with [0] — gets the character at position 0 (first character)
// ✅ Type coercion — JS automatically converts numbers to strings when you use +
// ✅ .toLowerCase() — lowercases the entire combined string at once
// ✅ .toString() — the explicit way to convert numbers to strings
//
// 🔗 BUILDS ON: Exercise 03 — slice/index patterns
// 🚀 NEXT: Exercise 09 — The Emoji Cipher
