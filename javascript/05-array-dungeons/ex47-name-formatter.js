// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 47: The Name Formatter
// MODULE: Array Dungeons | TOPIC: map(), String Methods, sort()
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// The Acme Corp HR department inherited a disaster: the old database
// stored every employee name in SCREAMING ALL CAPS, first name first.
// The new system needs "Last, First" in proper Title Case, sorted
// alphabetically. Your job is to rescue these names with a clean
// map() + sort() pipeline.
//
// 🎯 YOUR MISSION:
// 1) Start with this array of 6 SHOUTING names:
//    ["JOHN SMITH", "JANE DOE", "ALEX RIVERA", "SAM PARK", "MORGAN CHEN", "JAMIE TORRES"]
// 2) Use map() to transform each name:
//    a) split(" ") to get [firstName, lastName]
//    b) Write a titleCase helper: first letter uppercase, rest lowercase
//    c) Reformat as "Last, First"
// 3) Chain .sort() to sort alphabetically
// 4) Log each formatted name with its index number
//
// 💡 HINT: s.charAt(0).toUpperCase() + s.slice(1).toLowerCase() converts
//    any casing to Title Case for a single word.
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

const rawNames = [
  "JOHN SMITH",
  "JANE DOE",
  "ALEX RIVERA",
  "SAM PARK",
  "MORGAN CHEN",
  "JAMIE TORRES",
];

// Helper: converts "SMITH" → "Smith" or "smith" → "Smith"
const titleCase = word =>
  word.charAt(0).toUpperCase() + word.slice(1).toLowerCase();

// Pipeline: map to reformat, then sort alphabetically
const formatted = rawNames
  .map(fullName => {
    const [first, last] = fullName.split(" "); // destructure the two parts
    return `${titleCase(last)}, ${titleCase(first)}`; // "Last, First"
  })
  .sort(); // default sort compares strings lexicographically — perfect here

// Log with 1-based index
console.log("=== Formatted Employee Directory ===");
formatted.forEach((name, i) =>
  console.log(`  ${i + 1}. ${name}`)
);

// Expected output (sorted):
//   1. Chen, Morgan
//   2. Doe, Jane
//   3. Park, Sam
//   4. Rivera, Alex
//   5. Smith, John
//   6. Torres, Jamie

// --- Bonus: show the original vs formatted side by side ---
console.log("\n=== Before / After ===");
rawNames.forEach((raw, i) => {
  const [first, last] = raw.split(" ");
  const fixed = `${titleCase(last)}, ${titleCase(first)}`;
  console.log(`  "${raw}" → "${fixed}"`);
});

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ map() for transformation — each item goes in raw, comes out reformatted;
//    the original array is never mutated
// ✅ split(), charAt(), toUpperCase(), toLowerCase(), slice() — string method
//    toolkit for reshaping text data
// ✅ sort() for strings — with no comparator, .sort() uses Unicode order which
//    works correctly for standard alphabetical sorting
//
// 🔗 BUILDS ON: Exercise 46 — Inventory Reducer (reduce with complex accumulator)
// 🚀 NEXT: Exercise 48 — The Missing Number (mathematical algorithm + reduce())
