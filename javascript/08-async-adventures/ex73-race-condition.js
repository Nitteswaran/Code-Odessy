// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 73: The Race Condition
// MODULE: Async Adventures | TOPIC: Promise.race() + Promise.allSettled()
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your app has two data sources — a blazing-fast cache and a
// slower-but-fresher database. You want whichever responds first.
// But you also need to know what happened to ALL sources, even
// if one failed. Two different Promise combinators handle each need.
//
// 🎯 YOUR MISSION:
// 1) Create fastCache() — resolves in 200ms with "cache data"
// 2) Create slowDB() — resolves in 800ms with "fresh database data"
// 3) Use Promise.race([fastCache(), slowDB()]) and log the winner
// 4) Create thirdSource() that REJECTS after 300ms
// 5) Use Promise.allSettled() on all three to see every outcome
// 6) Log whether each settled promise was fulfilled or rejected
//
// 💡 HINT: allSettled() result is [{status:'fulfilled', value:...}, {status:'rejected', reason:...}]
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

// Data source 1: fast cache (200ms)
async function fastCache() {
  await sleep(200);
  return { source: "CACHE", data: { user: "Alice", cached: true }, ms: 200 };
}

// Data source 2: slow database (800ms)
async function slowDB() {
  await sleep(800);
  return { source: "DATABASE", data: { user: "Alice", fresh: true }, ms: 800 };
}

// Data source 3: unreliable third-party API (rejects at 300ms)
async function thirdSource() {
  await sleep(300);
  throw new Error("Third-party API: 503 Service Unavailable");
}

// ── DEMO 1: Promise.race() ──────────────────────────────
async function demoRace() {
  console.log("🏎️  RACE: Which data source wins?\n");
  const winner = await Promise.race([fastCache(), slowDB()]);
  console.log(`🥇 Winner: ${winner.source} (resolved in ~${winner.ms}ms)`);
  console.log("   Data:", winner.data);
}

// ── DEMO 2: Promise.allSettled() ────────────────────────
async function demoAllSettled() {
  console.log("\n📊 ALLSETTLED: Checking all three sources...\n");
  const results = await Promise.allSettled([fastCache(), slowDB(), thirdSource()]);

  results.forEach((result, i) => {
    const name = ["fastCache", "slowDB", "thirdSource"][i];
    if (result.status === "fulfilled") {
      console.log(`✅ ${name}: fulfilled with "${result.value.source}" data`);
    } else {
      console.log(`❌ ${name}: rejected — "${result.reason.message}"`);
    }
  });

  // Count successes
  const successes = results.filter(r => r.status === "fulfilled").length;
  console.log(`\n📈 ${successes}/${results.length} sources succeeded.`);
}

// Run both demos
async function main() {
  await demoRace();
  await demoAllSettled();
}

main();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Promise.race() — resolves/rejects as soon as ANY promise settles first
// ✅ Promise.allSettled() — waits for ALL promises; never rejects, always gives status
// ✅ Rejection vs failure — allSettled treats rejection as a data point, not a crash
//
// 🔗 BUILDS ON: Exercise 72 — multiple async operations
// 🚀 NEXT: Exercise 74 — The Parallel Fetcher
