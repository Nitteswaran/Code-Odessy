// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 05: The Glitch Filter
// MODULE: Cipher Lab | TOPIC: String Cleaning Methods
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your space station's communication system has developed a glitch — incoming
// messages arrive with random extra spaces on both ends and completely mangled
// capitalization. The engineers are busy patching the hull breach, so it falls
// to you to write a software filter that cleans every message before it
// displays on the crew's screens.
//
// 🎯 YOUR MISSION:
// 1) Start with: const message = "  hELLo fRoM mARS   "
// 2) Trim the whitespace from both ends
// 3) Convert to proper Title Case (first letter of each word capitalized, rest lowercase)
// 4) Log: "✅ Clean message: Hello From Mars"
//
// 💡 HINT: There's no built-in .toTitleCase() in JavaScript. You'll need to split
//    the string by spaces, fix each word individually, then rejoin. Look up
//    "JavaScript array map method". Real engineers look things up — that's not cheating.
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
// const message = "  hELLo fRoM mARS   ";
//
// // Step 1: Trim whitespace from both sides
// const trimmed = message.trim(); // "hELLo fRoM mARS"
//
// // Step 2: Title Case each word
// // - split(" ") breaks into ["hELLo", "fRoM", "mARS"]
// // - map() transforms each word
// // - charAt(0).toUpperCase() capitalizes the first letter
// // - slice(1).toLowerCase() lowercases everything else
// // - join(" ") puts the words back together
// const clean = trimmed
//   .split(" ")
//   .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
//   .join(" ");
//
// console.log(`✅ Clean message: ${clean}`);
// // Output: ✅ Clean message: Hello From Mars
//
// // BONUS: Make it a reusable function
// function titleCase(str) {
//   return str.trim().split(" ").map(w => w.charAt(0).toUpperCase() + w.slice(1).toLowerCase()).join(" ");
// }
// console.log(titleCase("  wElCoMe tO sPaCe sTaTiOn aLpHa   "));
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ .trim() — removes leading and trailing whitespace (not middle spaces)
// ✅ .split(" ") — breaks a string into an array using a space as delimiter
// ✅ .map() — transforms every element in an array, returns a new array
// ✅ .charAt(0) — gets the character at a specific index (same as [0])
// ✅ .toUpperCase() / .toLowerCase() — case conversion methods
//
// 🔗 BUILDS ON: Exercise 02 & 03 — split/join patterns
// 🚀 NEXT: Exercise 06 — The Receipt Printer
