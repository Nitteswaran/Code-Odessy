// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 78: The Error Handler
// MODULE: Async Adventures | TOPIC: Graceful Degradation + Fallback Chain
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your app calls three external services — any of which might fail.
// Rather than crash, you gracefully degrade: try the primary source,
// fall back to a secondary, fall back to cached data. The user always
// sees something useful, never an unhandled error or empty screen.
//
// 🎯 YOUR MISSION:
// 1) primaryAPI() — always throws (simulates a down service)
// 2) secondaryAPI() — fails 50% of the time
// 3) cachedData() — always succeeds (stale but reliable)
// 4) getData() tries primary → secondary → cached with try/catch at each step
// 5) Log which source was ultimately used
// 6) The caller of getData() should NEVER receive an uncaught error
//
// 💡 HINT: Nested try/catch blocks let each fallback attempt handle its own error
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

// Source 1: Primary API — always fails (server is down)
async function primaryAPI() {
  await sleep(200);
  throw new Error("Primary API: Connection refused (server down)");
}

// Source 2: Secondary API — 50% failure rate
async function secondaryAPI() {
  await sleep(300);
  if (Math.random() < 0.5) {
    throw new Error("Secondary API: Rate limit exceeded (429)");
  }
  return {
    source: "secondary",
    freshness: "recent",
    data: { temperature: 22, humidity: 65, windSpeed: 12 }
  };
}

// Source 3: Local cache — always works, but may be stale
async function cachedData() {
  await sleep(50);
  return {
    source: "cache",
    freshness: "stale (1h ago)",
    data: { temperature: 21, humidity: 67, windSpeed: 10 }
  };
}

// ── getData with graceful degradation ──────────────────
async function getData() {
  // Try primary
  try {
    console.log("  🔵 Trying primaryAPI...");
    const result = await primaryAPI();
    console.log("  ✅ Using PRIMARY data.");
    return result;
  } catch (err) {
    console.log(`  ❌ Primary failed: ${err.message}`);
  }

  // Fallback to secondary
  try {
    console.log("  🟡 Trying secondaryAPI...");
    const result = await secondaryAPI();
    console.log("  ✅ Using SECONDARY data.");
    return result;
  } catch (err) {
    console.log(`  ❌ Secondary failed: ${err.message}`);
  }

  // Last resort: cached data
  try {
    console.log("  🟠 Trying cachedData...");
    const result = await cachedData();
    console.log("  ✅ Using CACHED data (may be stale).");
    return result;
  } catch (err) {
    // This should never happen, but just in case:
    console.log(`  ❌ Cache failed: ${err.message}`);
    // Return a safe default rather than throwing
    return {
      source: "default",
      freshness: "unknown",
      data: { temperature: null, humidity: null, windSpeed: null }
    };
  }
}

// ── Run multiple times to see different outcomes ────────
async function main() {
  console.log("🌡️  WEATHER DATA FETCHER — Graceful Degradation Demo\n");

  for (let i = 1; i <= 3; i++) {
    console.log(`--- Run ${i} ---`);
    const weather = await getData();
    console.log(`📊 Result [${weather.source}] (${weather.freshness}):`);
    console.log(`   Temp: ${weather.data.temperature}°C, Humidity: ${weather.data.humidity}%`);
    console.log();
  }
}

main();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Graceful degradation — each source is tried in order; failure moves to next
// ✅ Never surface raw errors — the getData() contract is: always returns something useful
// ✅ Nested try/catch — each fallback level gets its own try/catch for clean separation
//
// 🔗 BUILDS ON: Exercise 75 — retry logic; Exercise 73 — handling rejections
// 🚀 NEXT: Exercise 79 — The Waterfall
