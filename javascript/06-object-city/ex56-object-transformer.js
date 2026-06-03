// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 56: The Object Transformer
// MODULE: Object City | TOPIC: reduce(), Dynamic Keys, O(1) Lookup
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your API returns a flat array of users — great for a list view, but
// the frontend also needs instant lookup by ID for profile modals and
// @mention autocomplete. Scanning the array every time is O(n). One
// reduce() transforms it into a lookup object where any user is one
// bracket access away — O(1), no matter how many users you have.
//
// 🎯 YOUR MISSION:
// 1) Start with an array of 6 users: [{id, name, role}]
// 2) Use reduce() to build idMap: {"1": user, "2": user, ...}
// 3) Build nameMap for reverse lookup: {"Zara": "1", ...}
// 4) Show the speed difference: idMap["3"] vs users.find(u => u.id === 3)
// 5) Write generic arrayToMap(arr, key) that works for any key field
//
// 💡 HINT: acc[item[key]] = item uses a dynamic key — item[key] evaluates
//    at runtime to whatever field name `key` holds (e.g., "id").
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

const users = [
  { id: 1, name: "Zara",   role: "admin"  },
  { id: 2, name: "Kael",   role: "user"   },
  { id: 3, name: "Lyria",  role: "admin"  },
  { id: 4, name: "Damon",  role: "mod"    },
  { id: 5, name: "Sera",   role: "user"   },
  { id: 6, name: "Torin",  role: "user"   },
];

// ─── Build idMap: {1: user, 2: user, ...} ──────────────────────────────
// reduce starts with {}, then each iteration adds one key to the accumulator
const idMap = users.reduce((acc, user) => {
  acc[user.id] = user;  // dynamic key: acc[1] = {...}, acc[2] = {...}, etc.
  return acc;
}, {});

console.log("=== idMap (lookup by ID) ===");
console.log(idMap);

// ─── Build nameMap: {"Zara": 1, "Kael": 2, ...} reverse lookup ─────────
const nameMap = users.reduce((acc, user) => {
  acc[user.name] = user.id;  // reverse: name → id
  return acc;
}, {});

console.log("\n=== nameMap (reverse: name → ID) ===");
console.log(nameMap);

// ─── O(1) vs O(n) lookup comparison ────────────────────────────────────
console.log("\n=== Lookup Comparison ===");

// O(n): array.find() scans from the start until it finds a match
const foundByFind = users.find(u => u.id === 3);
console.log("array.find():  ", foundByFind.name); // Lyria — scanned 3 items

// O(1): object bracket access jumps directly to the value
const foundByMap  = idMap[3];
console.log("idMap[3]:      ", foundByMap.name);  // Lyria — zero scanning

// For 6 users the difference is trivial; for 100,000 users it matters enormously.

// ─── Generic arrayToMap(arr, key) ──────────────────────────────────────
// Instead of hardcoding `user.id`, accept any key name as a string
function arrayToMap(arr, key) {
  return arr.reduce((acc, item) => {
    acc[item[key]] = item; // item[key] — dynamic field access by name
    return acc;
  }, {});
}

// Works for any field:
const byId   = arrayToMap(users, "id");
const byName = arrayToMap(users, "name");
const byRole = arrayToMap(users, "role"); // last user with each role wins

console.log("\n=== Generic arrayToMap ===");
console.log("byId[4]:       ", byId[4].name);       // Damon
console.log('byName["Sera"]:', byName["Sera"].id);  // 5
console.log('byRole["admin"]:', byRole["admin"].name); // Lyria (last admin)

// ─── Bonus: group by role (one-to-many) ────────────────────────────────
const groupedByRole = users.reduce((acc, user) => {
  if (!acc[user.role]) acc[user.role] = [];  // init array on first encounter
  acc[user.role].push(user.name);
  return acc;
}, {});

console.log("\n=== Grouped by Role ===");
Object.entries(groupedByRole).forEach(([role, names]) =>
  console.log(`  ${role}: [${names.join(", ")}]`)
);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ reduce() for object building — the accumulator doesn't have to be a
//    number; starting with {} and adding keys each iteration is a core pattern
// ✅ Dynamic keys obj[key] — allows using a runtime variable as a property
//    name; essential for generic, reusable utility functions
// ✅ O(1) lookup benefit — object property access is constant time regardless
//    of object size; array.find() degrades linearly — critical at scale
//
// 🔗 BUILDS ON: Exercise 55 — Deep Clone (object reference mechanics)
// 🚀 NEXT: Exercise 57 — The Stats Calculator (array-of-objects analytics)
