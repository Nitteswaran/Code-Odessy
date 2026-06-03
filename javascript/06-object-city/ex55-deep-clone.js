// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 55: The Deep Clone
// MODULE: Object City | TOPIC: Shallow vs Deep Copy, JSON, structuredClone
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A critical bug hit production: a developer "copied" a game save object,
// modified the copy's inventory, and accidentally wiped the original save.
// Hours of gameplay vanished. Today you'll reproduce that bug, understand
// exactly why it happens, and master three ways to fix it — each with
// different trade-offs.
//
// 🎯 YOUR MISSION:
// 1) Create an original object with nested arrays and objects
// 2) Make a shallow copy with spread — then modify nested data and
//    watch the original change too (reproduce the bug)
// 3) Deep copy with JSON.parse(JSON.stringify(obj)) — show it works,
//    then show what it LOSES (functions, undefined, Date objects)
// 4) Deep copy with structuredClone() — the modern standard
// 5) Verify each approach: log original after modifying the copy
//
// 💡 HINT: Objects and arrays in JavaScript are stored by REFERENCE.
//    Copying an object copies the reference, not the data — both
//    variables point to the same thing in memory.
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

const original = {
  hero:      "Zara",
  level:     12,
  inventory: ["Sword", "Shield"],       // nested array
  stats:     { hp: 100, attack: 25 },  // nested object
  greet:     function() { return `Hi, I'm ${this.hero}`; }, // function
  lastSaved: new Date("2026-06-01"),    // Date object
};

console.log("=== ORIGINAL (baseline) ===");
console.log("  hero:", original.hero);
console.log("  inventory:", original.inventory);
console.log("  stats.hp:", original.stats.hp);

// ─── BUG DEMO: Shallow Copy with Spread ────────────────────────────────
console.log("\n=== SHALLOW COPY — The Bug ===");
const shallowCopy = { ...original };

// Top-level primitives ARE independent (strings, numbers are copied by value)
shallowCopy.hero = "Imposter";
console.log("After shallowCopy.hero = 'Imposter':");
console.log("  shallowCopy.hero:", shallowCopy.hero);   // Imposter
console.log("  original.hero:   ", original.hero);      // Zara ✅ unaffected

// Nested objects are SHARED — modifying one modifies both
shallowCopy.inventory.push("Cursed Amulet");
shallowCopy.stats.hp = 0;
console.log("After modifying nested inventory and stats on shallowCopy:");
console.log("  shallowCopy.inventory:", shallowCopy.inventory); // has Cursed Amulet
console.log("  original.inventory:   ", original.inventory);   // ALSO has Cursed Amulet!
console.log("  original.stats.hp:    ", original.stats.hp);    // 0!  ← the bug

// ─── FIX 1: JSON round-trip ────────────────────────────────────────────
console.log("\n=== JSON Clone — Works + Limitations ===");
const jsonClone = JSON.parse(JSON.stringify(original));

jsonClone.inventory.push("Stolen Gem");
jsonClone.stats.hp = 999;
console.log("After modifying jsonClone's nested data:");
console.log("  original.inventory:", original.inventory); // unchanged ✅
console.log("  original.stats.hp:", original.stats.hp);  // unchanged ✅

// What JSON.stringify LOSES:
console.log("  jsonClone.greet:   ", jsonClone.greet);    // undefined — function lost!
console.log("  jsonClone.lastSaved type:", typeof jsonClone.lastSaved); // string, not Date!
console.log("  (JSON cannot serialize functions or Dates properly)");

// ─── FIX 2: structuredClone() — the modern standard ───────────────────
console.log("\n=== structuredClone() — The Right Way ===");
// Reset original's nested data first (was mutated by the shallow copy bug above)
original.inventory = ["Sword", "Shield"];
original.stats.hp  = 100;

const deepClone = structuredClone(original);

deepClone.inventory.push("Golden Crown");
deepClone.stats.hp = 1;
console.log("After modifying deepClone:");
console.log("  original.inventory:", original.inventory); // ["Sword","Shield"] ✅
console.log("  original.stats.hp:", original.stats.hp);  // 100 ✅
// Note: structuredClone also cannot clone functions (throws or omits),
// but it correctly handles Dates, Sets, Maps, ArrayBuffers, etc.
console.log("  deepClone.lastSaved is Date:", deepClone.lastSaved instanceof Date); // true ✅

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Reference vs value — primitives (string, number, boolean) are copied
//    by value; objects and arrays are copied by reference (pointer only)
// ✅ JSON clone trick — JSON.parse(JSON.stringify(obj)) is a quick deep
//    clone, but silently drops functions, undefined, Dates, Maps, Sets
// ✅ structuredClone() — built-in since Node 17 / modern browsers; handles
//    Dates, Sets, Maps, ArrayBuffers; the correct default for deep cloning
//
// 🔗 BUILDS ON: Exercise 54 — Destructured Mission (object access patterns)
// 🚀 NEXT: Exercise 56 — The Object Transformer (array → object with reduce())
