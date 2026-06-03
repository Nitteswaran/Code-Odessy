// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 06: The Receipt Printer
// MODULE: Cipher Lab | TOPIC: String Padding & Number Formatting
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building a point-of-sale system for Zeke's Retro Diner, a 1950s-themed
// joint where the jukebox plays and the receipts must look pixel-perfect.
// The paper roll is exactly 30 characters wide. Item names go on the left,
// prices go on the right — and they must line up perfectly every time.
//
// 🎯 YOUR MISSION:
// 1) Create 3 menu items, each with a name (string) and price (number)
// 2) Format each line so the name is left-aligned and the price is right-aligned,
//    together filling exactly 30 characters
// 3) Add a header line and a total line
// 4) Use .padEnd() to pad the name, and .padStart() to pad the price
//
// 💡 HINT: Look up "JavaScript padStart padEnd" — they let you pad a string to a
//    target length. Real engineers look things up — that's not cheating.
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
// const WIDTH = 30;
//
// const items = [
//   { name: "Classic Burger",  price: 12.99 },
//   { name: "Vanilla Shake",   price: 5.50  },
//   { name: "Waffle Fries",    price: 3.75  },
// ];
//
// // Helper: format one receipt line
// function receiptLine(name, price) {
//   const priceStr = `$${price.toFixed(2)}`;
//   // padEnd fills name to (WIDTH - priceStr.length) chars
//   // padStart fills priceStr to its own length (already right-length)
//   const nameCol = name.padEnd(WIDTH - priceStr.length);
//   return nameCol + priceStr;
// }
//
// const separator = "─".repeat(WIDTH);
// const total = items.reduce((sum, item) => sum + item.price, 0);
//
// console.log("ZEKE'S RETRO DINER".padStart((WIDTH + 18) / 2));
// console.log(separator);
// items.forEach(item => console.log(receiptLine(item.name, item.price)));
// console.log(separator);
// console.log(receiptLine("TOTAL", total));
// console.log(separator);
// console.log("   Thank you, come again!   ");
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ .padEnd(length) — adds spaces to the RIGHT until the string is 'length' chars long
// ✅ .padStart(length) — adds spaces to the LEFT until the string is 'length' chars long
// ✅ .toFixed(2) — formats a number with exactly 2 decimal places (returns a string)
// ✅ String alignment — combining padEnd + padStart gives you columnar output
//
// 🔗 BUILDS ON: Exercise 04 — template literals, string composition
// 🚀 NEXT: Exercise 07 — The Morse Code Translator
