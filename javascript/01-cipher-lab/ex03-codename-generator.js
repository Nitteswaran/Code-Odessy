// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 03: The Codename Generator
// MODULE: Cipher Lab | TOPIC: String Slicing & Manipulation
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// The agency assigns codenames using a strict formula — it keeps agents
// anonymous even if their real name is overheard. The formula: take the
// first 3 letters of the first name (uppercase) + "_" + the last name
// reversed. Example: "James Bond" becomes "JAM_dnoB". You must build
// this generator so every new recruit gets their codename instantly.
//
// 🎯 YOUR MISSION:
// 1) Declare: firstName = "James", lastName = "Bond"
// 2) Extract the first 3 letters of firstName and uppercase them
// 3) Reverse lastName (hint: use split/reverse/join from ex02!)
// 4) Combine the parts with "_" in between
// 5) Log: "🔐 Agent codename: JAM_dnoB"
//
// 💡 HINT: Look up "JavaScript slice" — slice(start, end) extracts part of a string.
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
// const firstName = "James";
// const lastName = "Bond";
//
// // slice(0, 3) extracts characters at index 0, 1, 2 (stops BEFORE index 3)
// const codePrefix = firstName.slice(0, 3).toUpperCase(); // "JAM"
//
// // Reuse the split/reverse/join pattern from ex02
// const reversedLast = lastName.split("").reverse().join(""); // "dnoB"
//
// // Combine with underscore separator
// const codename = `${codePrefix}_${reversedLast}`;
//
// console.log(`🔐 Agent codename: ${codename}`);
// // Output: 🔐 Agent codename: JAM_dnoB
//
// // BONUS: Try it with your own name!
// // const myFirstName = "Alice";
// // const myLastName = "Chen";
// // console.log(`🔐 Your codename: ${myFirstName.slice(0,3).toUpperCase()}_${myLastName.split("").reverse().join("")}`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ .slice(start, end) — extracts a substring; end index is NOT included
// ✅ .toUpperCase() — uppercases without mutating the original
// ✅ .split("").reverse().join("") — the classic string-reversal pattern
// ✅ Template literals — cleaner than + concatenation for building strings
//
// 🔗 BUILDS ON: Exercise 02 — split/reverse/join pattern
// 🚀 NEXT: Exercise 04 — The Mad Libs Machine
