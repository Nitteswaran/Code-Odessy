// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 72: The Sequential Chef
// MODULE: Async Adventures | TOPIC: Chained Async Functions
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A Michelin-star restaurant kitchen runs on ruthless precision.
// Every dish follows a strict pipeline: prep ingredients → cook →
// plate → serve. Each stage takes real time and depends on the
// previous stage completing perfectly. One async chain to rule them all.
//
// 🎯 YOUR MISSION:
// 1) Create sleep(ms) helper (same as ex71)
// 2) Create 4 async stage functions: prepIngredients(), cook(), plate(), serve()
// 3) Each stage logs what's happening, waits (simulates real time), returns dish status
// 4) Chain them sequentially in cookDish() using await
// 5) Pass status from one stage to the next
// 6) Log total cooking time at the end
//
// 💡 HINT: Each function receives the result of the previous and returns an updated value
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

const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

async function prepIngredients() {
  console.log("🥕 [PREP] Chopping vegetables and measuring ingredients...");
  await sleep(2000);
  console.log("✅ [PREP] Ingredients ready.");
  return { stage: "prepped", ingredients: ["carrots", "onions", "garlic", "thyme"] };
}

async function cook(dish) {
  console.log(`🍳 [COOK] Cooking ${dish.ingredients.join(", ")}...`);
  await sleep(3000);
  console.log("✅ [COOK] Dish cooked to perfection.");
  return { ...dish, stage: "cooked", temperature: "72°C" };
}

async function plate(dish) {
  console.log(`🍽️  [PLATE] Artfully plating at ${dish.temperature}...`);
  await sleep(1000);
  console.log("✅ [PLATE] Plated with garnish.");
  return { ...dish, stage: "plated", presentation: "exquisite" };
}

async function serve(dish) {
  console.log(`🛎️  [SERVE] Delivering ${dish.presentation} dish to table 7...`);
  await sleep(500);
  console.log("✅ [SERVE] Bon appétit!");
  return { ...dish, stage: "served", deliveredAt: new Date().toISOString() };
}

async function cookDish() {
  console.log("═══════════════════════════════════");
  console.log("  🍴 KITCHEN: Starting order...");
  console.log("═══════════════════════════════════\n");

  const start = Date.now();

  try {
    let dish = await prepIngredients();
    console.log();
    dish = await cook(dish);
    console.log();
    dish = await plate(dish);
    console.log();
    dish = await serve(dish);

    const elapsed = ((Date.now() - start) / 1000).toFixed(1);
    console.log(`\n🏆 Order complete in ${elapsed}s!`);
    console.log("Final dish:", dish);
  } catch (error) {
    console.error("🔥 Kitchen disaster!", error.message);
  }
}

cookDish();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Async function chaining — sequential await creates a step-by-step pipeline
// ✅ Data threading — each async step receives and enriches the previous result
// ✅ try/catch with async — wraps the whole chain; any stage failure is caught once
//
// 🔗 BUILDS ON: Exercise 71 — sleep() and basic async/await
// 🚀 NEXT: Exercise 73 — The Race Condition
