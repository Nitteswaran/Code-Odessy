// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 07: The Morse Code Translator
// MODULE: Cipher Lab | TOPIC: Objects as Lookup Maps
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You've intercepted a distress signal from a vessel drifting near the asteroid
// belt. The signal pulses in Morse code. Your station's computer can receive the
// raw dots and dashes — but only your custom decoder can translate them back into
// words the crew can read. Time is critical. Build it now.
//
// 🎯 YOUR MISSION:
// 1) Create a morseCode object mapping at least letters A-H and digits 0-4
//    to their Morse equivalents (e.g., A: ".-", B: "-...", etc.)
// 2) Write a function encode(word) that translates a plain word to Morse,
//    with a space between each letter's code
// 3) Test it with the word "HELLO"
// 4) Log: "📡 HELLO in Morse: .... . .-.. .-.. ---"
//
// 💡 HINT: Look up "JavaScript object property access" — use bracket notation
//    obj[key] to look up a character in your morseCode map.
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
// // Object used as a lookup map / dictionary
// const morseCode = {
//   A: ".-",   B: "-...", C: "-.-.", D: "-..",  E: ".",
//   F: "..-.", G: "--.",  H: "....", I: "..",   J: ".---",
//   K: "-.-",  L: ".-..", M: "--",   N: "-.",   O: "---",
//   P: ".--.", Q: "--.-", R: ".-.",  S: "...",  T: "-",
//   U: "..-",  V: "...-", W: ".--",  X: "-..-", Y: "-.--",
//   Z: "--..",
//   "0": "-----", "1": ".----", "2": "..---",
//   "3": "...--", "4": "....-",
// };
//
// function encode(word) {
//   // split("") → array of characters
//   // map each char → its morse code (or "?" if unknown)
//   // join(" ") → space between each letter's code
//   return word
//     .toUpperCase()
//     .split("")
//     .map(char => morseCode[char] || "?")
//     .join(" ");
// }
//
// const word = "HELLO";
// console.log(`📡 ${word} in Morse: ${encode(word)}`);
// // Output: 📡 HELLO in Morse: .... . .-.. .-.. ---
//
// console.log(`📡 SOS in Morse: ${encode("SOS")}`);
// // Output: 📡 SOS in Morse: ... --- ...
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Object as a map/dictionary — key-value pairs used for fast lookups
// ✅ Bracket notation obj[key] — lets you look up a dynamic key (variable)
// ✅ .split("").map().join() — the array pipeline for character-by-character transforms
// ✅ Fallback with || — morseCode[char] || "?" handles unknown characters safely
//
// 🔗 BUILDS ON: Exercise 05 — map() on arrays
// 🚀 NEXT: Exercise 08 — The Username Builder
