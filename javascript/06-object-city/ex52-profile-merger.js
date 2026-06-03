// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 52: The Profile Merger
// MODULE: Object City | TOPIC: Spread Operator, Immutability
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Users update their account profiles daily — changing their email,
// adding a phone number, moving to a new city. Your backend must apply
// those changes to produce an updated profile WITHOUT touching the
// original record (audit logs depend on it). Spread is the tool;
// immutability is the discipline.
//
// 🎯 YOUR MISSION:
// 1) Create existingProfile with 6+ fields including a nested address object
// 2) Create updates with 2 overlapping fields and 2 new fields
// 3) Merge: const merged = {...existingProfile, ...updates}
// 4) Verify the original is unchanged — log both before and after
// 5) Show Object.assign({}, existing, updates) produces the same result
// 6) Demonstrate the shallow-copy trap: modifying a nested object in
//    merged still affects the original
//
// 💡 HINT: Spread {...a, ...b} is equivalent to Object.assign({}, a, b).
//    Both are SHALLOW — nested objects are still shared by reference.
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

const existingProfile = {
  id:        "usr_001",
  username:  "shadow_zara",
  email:     "zara@realms.io",
  level:     12,
  premium:   false,
  address: {          // nested object — this is where shallow copy bites you
    city:    "Stonehaven",
    country: "Eldoria",
  },
};

const updates = {
  email:    "z.nightblade@realms.io", // overlapping — replaces existing
  premium:  true,                     // overlapping — replaces existing
  phone:    "+1-555-ROGUE",           // new field
  lastSeen: "2026-06-03",             // new field
};

// ─── Method 1: Spread merge ────────────────────────────────────────────
// Right-side properties win when keys collide — updates.email beats existingProfile.email
const mergedSpread = { ...existingProfile, ...updates };

console.log("=== Spread Merge ===");
console.log("Original email:", existingProfile.email);  // unchanged: zara@realms.io
console.log("Merged email:  ", mergedSpread.email);     // updated:   z.nightblade@realms.io
console.log("Original premium:", existingProfile.premium); // false
console.log("Merged premium:  ", mergedSpread.premium);    // true
console.log("Merged phone:    ", mergedSpread.phone);      // new field present

// ─── Method 2: Object.assign ───────────────────────────────────────────
// {} as first arg means a fresh target — existing is never modified
const mergedAssign = Object.assign({}, existingProfile, updates);

console.log("\n=== Object.assign ===");
console.log("Same result as spread:", JSON.stringify(mergedSpread) === JSON.stringify(mergedAssign));

// ─── Shallow Copy Trap ─────────────────────────────────────────────────
// The `address` nested object is SHARED between existingProfile and mergedSpread.
// Modifying it on merged will ALSO change the original!
console.log("\n=== Shallow Copy Trap ===");
console.log("Before: original city:", existingProfile.address.city); // Stonehaven

mergedSpread.address.city = "New Ironforge"; // mutate nested object on MERGED

console.log("After:  original city:", existingProfile.address.city); // New Ironforge!
console.log("(The original changed — that's the shallow-copy trap)");

// Fix: spread the nested object too
const safelyMerged = {
  ...existingProfile,
  ...updates,
  address: { ...existingProfile.address }, // deep copy the nested level
};
safelyMerged.address.city = "Crystal Peak";
console.log("\n=== Safe nested merge ===");
console.log("safelyMerged city:", safelyMerged.address.city);     // Crystal Peak
console.log("original city unchanged:", existingProfile.address.city); // New Ironforge (from above)

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Spread {...a, ...b} for immutable object merge — creates a brand-new
//    object; later keys overwrite earlier ones when names collide
// ✅ Immutability principle — never mutate the original; always produce
//    a new object to keep previous state available for logs, undo, etc.
// ✅ Shallow vs deep concern — spread only copies the top level; nested
//    objects are still shared references; spread nested objects explicitly
//    or use structuredClone() (see Exercise 55) for full independence
//
// 🔗 BUILDS ON: Exercise 51 — Character Builder (objects and their properties)
// 🚀 NEXT: Exercise 53 — The Inventory System (dynamic keys, CRUD on objects)
