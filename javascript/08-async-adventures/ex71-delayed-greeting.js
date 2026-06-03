// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 71: The Delayed Greeting
// MODULE: Async Adventures | TOPIC: Promisified setTimeout + async/await
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building a cinematic intro sequence for a spy game.
// Messages must appear one after another with dramatic pauses —
// not all at once. The raw setTimeout callback style looks messy
// and nests horribly. Promises and async/await save the day.
//
// 🎯 YOUR MISSION:
// 1) Create sleep(ms) that returns a Promise resolving after ms milliseconds
// 2) Create an async function runIntro()
// 3) await sleep() between each console.log message
// 4) Show 5 messages with varied dramatic delays
// 5) Log total elapsed time at the end
// 6) Call runIntro() to start the sequence
//
// 💡 HINT: new Promise(resolve => setTimeout(resolve, ms))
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

// Wrap setTimeout in a Promise so we can await it
const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

async function runIntro() {
  const startTime = Date.now();
  console.log("⏳ Initializing secure connection...");

  await sleep(1200);
  console.log("🔐 Identity verified. Welcome, Agent.");

  await sleep(800);
  console.log("📁 Loading mission briefing...");

  await sleep(1500);
  console.log("🎯 Target acquired: Operation Silent Keyboard.");

  await sleep(600);
  console.log("🚀 Your mission begins NOW. Good luck.");

  const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
  console.log(`\n✅ Intro sequence complete in ${elapsed}s`);
}

runIntro();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Promisify setTimeout — wrap in new Promise; resolve is the callback
// ✅ async/await syntax — makes async code read like synchronous code
// ✅ Sequential execution — each await pauses the function until the promise resolves
//
// 🔗 BUILDS ON: Starting fresh with Promises!
// 🚀 NEXT: Exercise 72 — The Sequential Chef
