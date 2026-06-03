// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 46: The Inventory Reducer
// MODULE: Array Dungeons | TOPIC: reduce(), Complex Accumulator
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your RPG hero is about to cross the Narrowpass Bridge — the toll
// keeper demands a full inventory declaration. You need total weight,
// total value, the name of the heaviest item, AND the most valuable
// item. The catch: you're only allowed ONE pass through your pack.
// One reduce() to rule them all.
//
// 🎯 YOUR MISSION:
// 1) Create an array of 8 items, each with {name, weight, value}
// 2) Use a SINGLE reduce() call with initial accumulator:
//    {totalWeight: 0, totalValue: 0, heaviest: null, mostValuable: null}
// 3) In each iteration, update ALL four properties of the accumulator
// 4) Use ternary expressions to track heaviest and mostValuable
// 5) Log a full formatted inventory report at the end
//
// 💡 HINT: For tracking heaviest, check if acc.heaviest is null (first
//    item) OR if current item's weight beats the stored one.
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

const items = [
  { name: "Iron Sword",      weight: 4.5,  value: 120  },
  { name: "Health Potions",  weight: 1.2,  value: 80   },
  { name: "Dragon Scales",   weight: 8.0,  value: 950  },
  { name: "Magic Staff",     weight: 3.0,  value: 600  },
  { name: "Gold Coins",      weight: 5.5,  value: 500  },
  { name: "Enchanted Boots", weight: 1.8,  value: 340  },
  { name: "Ancient Tome",    weight: 2.3,  value: 275  },
  { name: "Steel Shield",    weight: 7.2,  value: 180  },
];

// Single reduce() — all four stats computed in one pass
const report = items.reduce((acc, item) => ({
  // Running totals: just add each item's numbers
  totalWeight: acc.totalWeight + item.weight,
  totalValue:  acc.totalValue  + item.value,

  // Heaviest: keep acc.heaviest unless this item is heavier (or it's the first)
  heaviest:
    !acc.heaviest || item.weight > acc.heaviest.weight
      ? item
      : acc.heaviest,

  // Most valuable: keep acc.mostValuable unless this item is worth more
  mostValuable:
    !acc.mostValuable || item.value > acc.mostValuable.value
      ? item
      : acc.mostValuable,

}), { totalWeight: 0, totalValue: 0, heaviest: null, mostValuable: null });

// --- Print the full inventory report ---
console.log("╔══════════════════════════════════════╗");
console.log("║         HERO INVENTORY REPORT        ║");
console.log("╠══════════════════════════════════════╣");
items.forEach(item =>
  console.log(`║  ${item.name.padEnd(18)} ${String(item.weight + "kg").padEnd(7)} ${item.value}g`)
);
console.log("╠══════════════════════════════════════╣");
console.log(`║  Total Weight:  ${report.totalWeight.toFixed(1)}kg`.padEnd(39) + "║");
console.log(`║  Total Value:   ${report.totalValue}g`.padEnd(39) + "║");
console.log(`║  Heaviest:      ${report.heaviest.name} (${report.heaviest.weight}kg)`.padEnd(39) + "║");
console.log(`║  Most Valuable: ${report.mostValuable.name} (${report.mostValuable.value}g)`.padEnd(39) + "║");
console.log("╚══════════════════════════════════════╝");

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ reduce() with an object accumulator — the accumulator doesn't have
//    to be a number; it can be any shape, tracking multiple things at once
// ✅ Complex initial value — passing {totalWeight:0, totalValue:0,
//    heaviest:null, mostValuable:null} as the second argument to reduce()
// ✅ Conditional updates inside reduce — using !acc.heaviest (null check
//    on first iteration) combined with a comparison for subsequent ones
//
// 🔗 BUILDS ON: Exercise 45 — Quest Filter (filter() with multiple conditions)
// 🚀 NEXT: Exercise 47 — The Name Formatter (map() + string methods + sort())
