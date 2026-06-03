// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 59: The Object to Array
// MODULE: Object City | TOPIC: Object.keys(), Object.values(), Object.entries(), Object.fromEntries()
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your data pipeline connects three downstream systems: the audit
// logger only wants field NAMES, the price engine only wants VALUES,
// and the report formatter wants key-value PAIRS. Then a fourth system
// needs the data transformed back into an object after you've processed
// it. Four operations, four static methods — and a satisfying round-trip.
//
// 🎯 YOUR MISSION:
// 1) Define a product catalog item object with 6 properties
// 2) Object.keys() → array of property names
// 3) Object.values() → array of values
// 4) Object.entries() → array of [key, value] pairs
// 5) Map entries to formatted "key: value" strings
// 6) Object.fromEntries() to rebuild an object from transformed entries
// 7) Show the full round-trip: object → entries → transform → new object
//
// 💡 HINT: Object.fromEntries() is the inverse of Object.entries().
//    It accepts any iterable of [key, value] pairs — including the
//    result of .map() on Object.entries().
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

const product = {
  sku:      "SKU-SWORD-001",
  name:     "Enchanted Longsword",
  category: "Weapons",
  price:    249.99,
  inStock:  true,
  weight:   4.5,
};

// ─── Object.keys() → array of property names ──────────────────────────
const keys = Object.keys(product);
console.log("=== Object.keys() ===");
console.log(keys);
// ["sku", "name", "category", "price", "inStock", "weight"]
console.log(`  Count: ${keys.length} properties`);

// ─── Object.values() → array of values ────────────────────────────────
const values = Object.values(product);
console.log("\n=== Object.values() ===");
console.log(values);
// ["SKU-SWORD-001", "Enchanted Longsword", "Weapons", 249.99, true, 4.5]

// ─── Object.entries() → array of [key, value] pairs ───────────────────
const entries = Object.entries(product);
console.log("\n=== Object.entries() ===");
entries.forEach(([key, val]) => console.log(`  [${JSON.stringify(key)}, ${JSON.stringify(val)}]`));

// ─── Map entries to "key: value" strings ──────────────────────────────
const formatted = entries.map(([key, val]) => `${key}: ${val}`);
console.log("\n=== Formatted label strings ===");
formatted.forEach(str => console.log(`  "${str}"`));

// ─── Object.fromEntries() — rebuild from pairs ────────────────────────
// Simple round-trip: entries → fromEntries (should be identical to original)
const rebuilt = Object.fromEntries(entries);
console.log("\n=== Object.fromEntries() round-trip ===");
console.log("  Identical to original:", JSON.stringify(rebuilt) === JSON.stringify(product));

// ─── Useful transformation: capitalize all string values ───────────────
const transformed = Object.fromEntries(
  Object.entries(product).map(([key, val]) =>
    // Only transform string values; leave numbers and booleans alone
    [key, typeof val === "string" ? val.toUpperCase() : val]
  )
);
console.log("\n=== Transformed (strings uppercased) ===");
console.log(transformed);

// ─── Another practical transform: apply a 10% discount ─────────────────
const discounted = Object.fromEntries(
  Object.entries(product).map(([key, val]) =>
    [key, key === "price" ? parseFloat((val * 0.9).toFixed(2)) : val]
  )
);
console.log("\n=== Discounted (10% off price field) ===");
console.log(`  Original price:   $${product.price}`);
console.log(`  Discounted price: $${discounted.price}`);

// ─── Bonus: filter out specific keys using entries + fromEntries ────────
const publicFields = ["name", "category", "price", "inStock"];
const publicProduct = Object.fromEntries(
  Object.entries(product).filter(([key]) => publicFields.includes(key))
);
console.log("\n=== Public fields only (no sku, no weight) ===");
console.log(publicProduct);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Object.keys/values/entries — three views of the same object: names only,
//    values only, or pairs; all return arrays enabling full array method access
// ✅ entries() for transformation — map over [key, val] pairs to apply
//    per-field logic, then reassemble with fromEntries()
// ✅ Round-trip object → array → object — the entries/fromEntries pair is
//    the standard immutable pattern for transforming object shapes in a pipeline
//
// 🔗 BUILDS ON: Exercise 58 — Config Manager (deep object manipulation)
// 🚀 NEXT: Exercise 60 — The JSON Decoder (parse, stringify, try/catch)
