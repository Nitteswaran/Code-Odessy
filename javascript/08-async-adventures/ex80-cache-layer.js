// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 80: The Cache Layer
// MODULE: Async Adventures | TOPIC: Caching + TTL + Closure State
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your app makes expensive API calls that return the same data
// for 5 minutes. Fetching on every request burns time and money.
// A caching layer intercepts calls, serves fresh cached results
// instantly, and only hits the real API when the cache is stale.
//
// 🎯 YOUR MISSION:
// 1) Create expensiveAPICall(key) that takes ~1 second and logs what it does
// 2) Create createCache(ttlMs) that returns a cached version of any async fn
// 3) First call: CACHE MISS → fetch + store with timestamp
// 4) Subsequent calls within TTL: CACHE HIT → return cached data instantly
// 5) After TTL expires: CACHE MISS → re-fetch
// 6) Track and display cache hit rate statistics
//
// 💡 HINT: Store { value, expiresAt } in the cache; check Date.now() < expiresAt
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

// The "expensive" API that takes 1 second
async function expensiveAPICall(key) {
  await sleep(1000);
  return {
    key,
    data: `Fresh data for "${key}"`,
    fetchedAt: new Date().toISOString()
  };
}

// ── Cache Factory ───────────────────────────────────────
function createCache(ttlMs) {
  // Private state — only accessible via the returned function (closure!)
  const cache = {};
  let hits   = 0;
  let misses = 0;

  // Returns a cached wrapper around any async function
  async function cachedFetch(fn, key) {
    const now    = Date.now();
    const cached = cache[key];

    if (cached && now < cached.expiresAt) {
      // Cache HIT
      hits++;
      const remaining = ((cached.expiresAt - now) / 1000).toFixed(1);
      console.log(`✅ CACHE HIT  [${key}] — expires in ${remaining}s`);
      return cached.value;
    }

    // Cache MISS — fetch fresh data
    misses++;
    console.log(`❌ CACHE MISS [${key}] — fetching from API...`);
    const result = await fn(key);

    cache[key] = {
      value: result,
      expiresAt: Date.now() + ttlMs
    };

    console.log(`   💾 Cached "${key}" for ${ttlMs / 1000}s`);
    return result;
  }

  // Stats accessor
  cachedFetch.stats = () => {
    const total    = hits + misses;
    const hitRate  = total > 0 ? ((hits / total) * 100).toFixed(0) : 0;
    return { hits, misses, total, hitRate: `${hitRate}%` };
  };

  return cachedFetch;
}

// ── Demo ────────────────────────────────────────────────
async function main() {
  console.log("🗄️  CACHE LAYER — Demo with 3s TTL\n");

  const cached = createCache(3000); // 3 second TTL for demo

  // Call 1: Miss (cold cache)
  console.log("--- Call 1: 'weather' ---");
  const r1 = await cached(expensiveAPICall, "weather");
  console.log("   Result:", r1.data, "\n");

  // Call 2: Hit (within TTL)
  console.log("--- Call 2: 'weather' (immediately) ---");
  const r2 = await cached(expensiveAPICall, "weather");
  console.log("   Result:", r2.data, "\n");

  // Call 3: Different key — Miss
  console.log("--- Call 3: 'stocks' (new key) ---");
  const r3 = await cached(expensiveAPICall, "stocks");
  console.log("   Result:", r3.data, "\n");

  // Wait for TTL to expire
  console.log("⏳ Waiting 3.5s for TTL to expire...\n");
  await sleep(3500);

  // Call 4: Miss (TTL expired)
  console.log("--- Call 4: 'weather' (TTL expired) ---");
  const r4 = await cached(expensiveAPICall, "weather");
  console.log("   Result:", r4.data, "\n");

  // Stats
  console.log("═══════════════════════════════");
  console.log("📊 Cache Statistics:");
  console.log(cached.stats());
}

main();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Cache TTL pattern — store {value, expiresAt}; check Date.now() vs expiresAt
// ✅ Closure for private state — cache{} and hit/miss counters are invisible outside
// ✅ Higher-order async functions — createCache returns a function that wraps any async fn
//
// 🔗 BUILDS ON: Exercise 77 — in-memory data stores; closures from earlier modules
// 🚀 NEXT: Exercise 81 — The Joke Fetcher (API Quests!)
