// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 45: The Quest Filter
// MODULE: Array Dungeons | TOPIC: filter(), Multiple Optional Conditions
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You run the most popular RPG quest board in the realm. Adventurers
// pour in daily, each with different needs — some want easy gold runs,
// others crave legendary puzzles. Your board lets them filter quests
// by difficulty, type, and minimum gold reward. Not every filter needs
// to be set — absent filters simply don't restrict the results.
//
// 🎯 YOUR MISSION:
// 1) Create an array of 10 quest objects: {name, difficulty, type, goldReward}
// 2) Write filterQuests(quests, options) where options = {difficulty?, type?, minGold?}
// 3) Only apply a filter when that option is actually defined in options
// 4) Test: filter by difficulty="hard" AND minGold>500
// 5) Test: filter by type="puzzle" only — all difficulties should appear
//
// 💡 HINT: Short-circuit evaluation — (!value || condition) means
//    "skip this check if value is falsy, otherwise enforce it"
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

const quests = [
  { name: "Goblin Ambush",        difficulty: "easy",      type: "combat",  goldReward: 150 },
  { name: "Riddle of the Sphinx", difficulty: "hard",      type: "puzzle",  goldReward: 800 },
  { name: "Shadow Heist",         difficulty: "hard",      type: "stealth", goldReward: 650 },
  { name: "Troll Bridge",         difficulty: "easy",      type: "combat",  goldReward: 200 },
  { name: "Dragon's Labyrinth",   difficulty: "legendary", type: "puzzle",  goldReward: 2000 },
  { name: "Assassin's Contract",  difficulty: "legendary", type: "stealth", goldReward: 1500 },
  { name: "Crypt Cipher",         difficulty: "hard",      type: "puzzle",  goldReward: 550 },
  { name: "Forest Patrol",        difficulty: "easy",      type: "combat",  goldReward: 100 },
  { name: "Merchant Escort",      difficulty: "easy",      type: "stealth", goldReward: 250 },
  { name: "The Void Gate",        difficulty: "legendary", type: "combat",  goldReward: 3000 },
];

// filterQuests: only applies a filter when the option is defined (not undefined/null/falsy)
function filterQuests(quests, { difficulty, type, minGold } = {}) {
  return quests.filter(q =>
    // If `difficulty` is falsy → skip check. If truthy → enforce match.
    (!difficulty || q.difficulty === difficulty) &&
    (!type      || q.type === type)              &&
    (!minGold   || q.goldReward >= minGold)
  );
}

// --- Test 1: hard difficulty AND minimum 500 gold ---
console.log("=== Hard quests paying ≥500 gold ===");
const hardHighPay = filterQuests(quests, { difficulty: "hard", minGold: 500 });
hardHighPay.forEach(q =>
  console.log(`  ${q.name} | ${q.difficulty} | ${q.type} | ${q.goldReward}g`)
);
// Expected: Riddle of the Sphinx, Shadow Heist, Crypt Cipher

// --- Test 2: puzzle type only — no difficulty or gold restriction ---
console.log("\n=== All puzzle quests (any difficulty, any reward) ===");
const puzzles = filterQuests(quests, { type: "puzzle" });
puzzles.forEach(q =>
  console.log(`  ${q.name} | ${q.difficulty} | ${q.goldReward}g`)
);
// Expected: Riddle of the Sphinx, Dragon's Labyrinth, Crypt Cipher

// --- Test 3: no filters at all — returns every quest ---
console.log("\n=== No filters → all quests ===");
console.log(`  Total quests returned: ${filterQuests(quests).length}`); // 10

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ filter() with multiple conditions — chain &&-separated checks inside one .filter()
// ✅ Optional/destructured parameters with defaults — ({difficulty, type, minGold} = {})
//    means calling filterQuests(quests) without options won't crash
// ✅ Short-circuit evaluation — (!value || condition) elegantly skips unset filters
//    without if-chains or complex guard logic
//
// 🔗 BUILDS ON: Exercise 44 — Array Flattener (array manipulation fundamentals)
// 🚀 NEXT: Exercise 46 — The Inventory Reducer (reduce() with complex accumulators)
