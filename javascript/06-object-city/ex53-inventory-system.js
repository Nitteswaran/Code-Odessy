// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 53: The Inventory System
// MODULE: Object City | TOPIC: Dynamic Object Keys, CRUD
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You've been hired to build the warehouse management system for
// Dungeon Supply Co. Stock is tracked by SKU codes — short strings
// like "SKU001". You need full CRUD: add new products, remove
// discontinued ones, adjust quantities, and automatically flag items
// running low before they stock out.
//
// 🎯 YOUR MISSION:
// 1) Build an inventory object keyed by SKU: {"SKU001": {name, quantity, price}, ...}
//    with 5 starting items
// 2) addItem(sku, data): add a new SKU, warn if it already exists
// 3) removeItem(sku): delete a SKU, warn if not found
// 4) updateQuantity(sku, change): add/subtract stock, reject negative totals
// 5) findLowStock(threshold): return array of items below threshold qty
// 6) totalInventoryValue(): sum of (quantity * price) for all items
//
// 💡 HINT: Access object properties dynamically with obj[variable] —
//    inventory[sku] reads or writes whatever key `sku` holds at runtime.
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

// Starting inventory — keys are SKU strings, values are item objects
const inventory = {
  "SKU001": { name: "Iron Sword",       quantity: 24, price: 120  },
  "SKU002": { name: "Health Potion",    quantity:  3, price: 50   },
  "SKU003": { name: "Dragon Scale",     quantity: 11, price: 950  },
  "SKU004": { name: "Rope (50ft)",      quantity:  2, price: 15   },
  "SKU005": { name: "Enchanted Boots",  quantity:  7, price: 340  },
};

// addItem: create a new SKU entry; reject duplicates
function addItem(sku, data) {
  if (inventory[sku]) {
    console.log(`  WARN: ${sku} already exists. Use updateQuantity() to adjust stock.`);
    return;
  }
  inventory[sku] = data;
  console.log(`  ADD: ${sku} (${data.name}) added. Qty: ${data.quantity}`);
}

// removeItem: delete a SKU; warn if it doesn't exist
function removeItem(sku) {
  if (!inventory[sku]) {
    console.log(`  WARN: ${sku} not found in inventory.`);
    return;
  }
  const name = inventory[sku].name;
  delete inventory[sku];
  console.log(`  REMOVE: ${sku} (${name}) removed from inventory.`);
}

// updateQuantity: positive change = restock, negative = sell/consume
function updateQuantity(sku, change) {
  if (!inventory[sku]) {
    console.log(`  ERROR: ${sku} not found.`);
    return;
  }
  const newQty = inventory[sku].quantity + change;
  if (newQty < 0) {
    console.log(`  ERROR: Cannot reduce ${sku} by ${Math.abs(change)}. Only ${inventory[sku].quantity} in stock.`);
    return;
  }
  inventory[sku].quantity = newQty;
  const direction = change >= 0 ? `+${change}` : `${change}`;
  console.log(`  UPDATE: ${inventory[sku].name} quantity ${direction} → ${newQty}`);
}

// findLowStock: returns array of {sku, ...item} for items below threshold
function findLowStock(threshold) {
  return Object.entries(inventory)
    .filter(([, item]) => item.quantity < threshold)
    .map(([sku, item])  => ({ sku, ...item }));
}

// totalInventoryValue: sum of quantity * price across all items
function totalInventoryValue() {
  return Object.values(inventory)
    .reduce((total, item) => total + item.quantity * item.price, 0);
}

// ─── Demo ──────────────────────────────────────────────────────────────
console.log("=== CRUD Operations ===");
addItem("SKU006", { name: "Magic Wand", quantity: 5, price: 780 });
addItem("SKU001", { name: "duplicate!" });   // should warn
removeItem("SKU004");
removeItem("SKU999");                        // should warn
updateQuantity("SKU001", -10);              // sell 10 swords
updateQuantity("SKU002", 20);              // restock potions
updateQuantity("SKU003", -999);            // should error — not enough stock

console.log("\n=== Low Stock Alert (threshold = 5) ===");
const lowItems = findLowStock(5);
if (lowItems.length === 0) {
  console.log("  All items sufficiently stocked.");
} else {
  lowItems.forEach(i => console.log(`  ⚠️  ${i.sku}: ${i.name} — only ${i.quantity} left`));
}

console.log(`\n=== Total Inventory Value: ${totalInventoryValue().toLocaleString()}g ===`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Dynamic key access obj[variable] — lets you read and write properties
//    whose names you only know at runtime (like SKU strings from user input)
// ✅ CRUD pattern with objects — Create (obj[key]=data), Read (obj[key]),
//    Update (obj[key].field=val), Delete (delete obj[key])
// ✅ Conditional operations — checking if a key exists before operating on it
//    prevents silent failures; Object.entries() iterates key-value pairs
//
// 🔗 BUILDS ON: Exercise 52 — Profile Merger (spread and object mutation)
// 🚀 NEXT: Exercise 54 — The Destructured Mission (destructuring syntax)
