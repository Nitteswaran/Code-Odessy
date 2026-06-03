// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 58: The Config Manager
// MODULE: Object City | TOPIC: Deep Merge, Nested Objects, Spread Limitation
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your app ships with a deeply nested default configuration — database
// host, connection pool size, UI theme colors, feature flags. Users can
// drop in a partial config file to override just the fields they care
// about. The first attempt used spread, which silently wiped sibling
// fields. Today you'll write a recursive deepMerge() that handles it
// correctly.
//
// 🎯 YOUR MISSION:
// 1) Build defaultConfig with 3 levels of nesting (database, ui, features)
// 2) Build userConfig with partial overrides at different nesting levels
// 3) Show why {...defaultConfig, ...userConfig} BREAKS nested values
//    (the user's db object replaces the whole default db object)
// 4) Write deepMerge(base, override) that recursively merges nested objects
//    without losing any fields from either side
// 5) Verify the result contains all defaults + all overrides + nothing lost
//
// 💡 HINT: Recurse when a value is a plain object (not an array).
//    Check typeof val === "object" && !Array.isArray(val) && val !== null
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

const defaultConfig = {
  appName: "RealmOS",
  version: "1.0.0",
  database: {
    host:     "localhost",
    port:     5432,
    name:     "realmdb",
    pool: {
      min:  2,
      max: 10,
    },
  },
  ui: {
    theme:   "dark",
    colors: {
      primary:   "#6C63FF",
      secondary: "#FF6584",
    },
    fontSize: 16,
  },
  features: {
    analytics: true,
    betaMode:  false,
    maxRetries: 3,
  },
};

// User only wants to change db host and enable betaMode — they don't know/care
// about other fields
const userConfig = {
  database: {
    host: "prod-db.realms.io",  // change host only
  },
  ui: {
    theme: "light",             // change theme only
  },
  features: {
    betaMode: true,             // enable beta only
  },
};

// ─── BROKEN: Shallow spread ────────────────────────────────────────────
const brokenMerge = { ...defaultConfig, ...userConfig };

console.log("=== BROKEN shallow spread ===");
console.log("database.host:     ", brokenMerge.database.host);    // prod-db.realms.io ✅
console.log("database.port:     ", brokenMerge.database.port);    // undefined ❌ LOST!
console.log("database.pool:     ", brokenMerge.database.pool);    // undefined ❌ LOST!
// userConfig.database replaced the entire defaultConfig.database object

// ─── FIXED: Recursive deepMerge ────────────────────────────────────────
function deepMerge(base, override) {
  // Start with a shallow copy of base so we don't mutate it
  const result = { ...base };

  for (const key in override) {
    const overrideVal = override[key];
    const baseVal     = base[key];

    // If both values are plain (non-array, non-null) objects → recurse
    const isPlainObject = v =>
      typeof v === "object" && v !== null && !Array.isArray(v);

    if (isPlainObject(overrideVal) && isPlainObject(baseVal)) {
      result[key] = deepMerge(baseVal, overrideVal); // go deeper
    } else {
      result[key] = overrideVal; // primitive, array, or new key → override wins
    }
  }

  return result;
}

const config = deepMerge(defaultConfig, userConfig);

console.log("\n=== FIXED deep merge ===");
// Database: host changed, all other fields preserved
console.log("database.host:      ", config.database.host);         // prod-db.realms.io ✅
console.log("database.port:      ", config.database.port);         // 5432 ✅
console.log("database.pool.min:  ", config.database.pool.min);     // 2 ✅
console.log("database.pool.max:  ", config.database.pool.max);     // 10 ✅
// UI: theme changed, colors and fontSize preserved
console.log("ui.theme:           ", config.ui.theme);              // light ✅
console.log("ui.colors.primary:  ", config.ui.colors.primary);    // #6C63FF ✅
console.log("ui.fontSize:        ", config.ui.fontSize);           // 16 ✅
// Features: betaMode flipped, analytics and maxRetries preserved
console.log("features.betaMode:  ", config.features.betaMode);    // true ✅
console.log("features.analytics: ", config.features.analytics);   // true ✅

// Verify original is untouched (deepMerge is immutable)
console.log("\n=== Original defaultConfig untouched ===");
console.log("defaultConfig.database.host:", defaultConfig.database.host); // localhost ✅
console.log("defaultConfig.ui.theme:     ", defaultConfig.ui.theme);      // dark ✅

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Spread limitation for nested objects — {...a, ...b} only merges the
//    TOP level; nested objects from b completely replace those from a,
//    silently dropping all their sibling fields
// ✅ Recursive functions — deepMerge calls itself when it encounters an
//    object value, going deeper until it hits primitive leaves
// ✅ typeof check for plain objects — typeof v === "object" && !Array.isArray(v)
//    && v !== null correctly identifies plain objects vs arrays, null, primitives
//
// 🔗 BUILDS ON: Exercise 57 — Stats Calculator (complex object manipulation)
// 🚀 NEXT: Exercise 59 — The Object to Array (Object.keys/values/entries)
