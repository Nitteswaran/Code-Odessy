// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 74: The Parallel Fetcher
// MODULE: Async Adventures | TOPIC: Promise.all() + Performance
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your dashboard needs data from 3 different APIs: user profiles,
// activity stats, and notifications. Loading them one-by-one would
// take 3× as long. Promise.all() fires them all simultaneously and
// waits for every result — the difference is night and day.
//
// 🎯 YOUR MISSION:
// 1) Create 3 fake async data sources with realistic delays
// 2) Measure time for SEQUENTIAL loading (await each one separately)
// 3) Measure time for PARALLEL loading (Promise.all)
// 4) Show the speedup factor
// 5) Merge all results into one dashboard object
// 6) Handle the case where ONE source fails (Promise.all rejects entirely)
//
// 💡 HINT: Promise.all([a(), b(), c()]) starts all 3 simultaneously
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

// Simulated API endpoints with realistic delays
async function fetchUserProfile() {
  await sleep(600);
  return {
    id: 42,
    name: "Alex Rivera",
    role: "Senior Developer",
    avatar: "🧑‍💻"
  };
}

async function fetchActivityStats() {
  await sleep(800);
  return {
    commits: 147,
    pullRequests: 23,
    reviews: 61,
    streak: 14
  };
}

async function fetchNotifications() {
  await sleep(400);
  return {
    unread: 5,
    mentions: 2,
    items: ["PR approved", "Build passed", "New comment", "Deploy done", "Meeting in 10m"]
  };
}

// ── SEQUENTIAL LOADING ─────────────────────────────────
async function loadSequential() {
  console.log("🐌 SEQUENTIAL: Loading one at a time...\n");
  const start = Date.now();

  const profile       = await fetchUserProfile();
  const activityStats = await fetchActivityStats();
  const notifications = await fetchNotifications();

  const elapsed = Date.now() - start;
  console.log(`   Profile loaded:       ${profile.name}`);
  console.log(`   Activity loaded:      ${activityStats.commits} commits`);
  console.log(`   Notifications loaded: ${notifications.unread} unread`);
  console.log(`⏱️  Sequential time: ${elapsed}ms\n`);
  return elapsed;
}

// ── PARALLEL LOADING ───────────────────────────────────
async function loadParallel() {
  console.log("⚡ PARALLEL: Loading all at once with Promise.all...\n");
  const start = Date.now();

  const [profile, activityStats, notifications] = await Promise.all([
    fetchUserProfile(),
    fetchActivityStats(),
    fetchNotifications()
  ]);

  const elapsed = Date.now() - start;

  // Merge into dashboard object
  const dashboard = {
    user: profile,
    stats: activityStats,
    notifications: notifications,
    loadedAt: new Date().toISOString()
  };

  console.log("📊 Dashboard assembled:");
  console.log(JSON.stringify(dashboard, null, 2));
  console.log(`⏱️  Parallel time: ${elapsed}ms\n`);
  return elapsed;
}

// ── RUN COMPARISON ─────────────────────────────────────
async function main() {
  const seqTime = await loadSequential();
  const parTime = await loadParallel();

  const speedup = (seqTime / parTime).toFixed(1);
  console.log(`🚀 Parallel is ${speedup}× faster than sequential!`);
  console.log(`   Saved ${seqTime - parTime}ms of waiting.`);
}

main();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Promise.all() — fires all promises simultaneously; resolves when ALL succeed
// ✅ Destructuring results — [a, b, c] = await Promise.all([...]) is clean and readable
// ✅ Performance matters — parallel I/O is one of the biggest easy wins in JavaScript
//
// 🔗 BUILDS ON: Exercise 73 — Promise combinators
// 🚀 NEXT: Exercise 75 — The Retry Machine
