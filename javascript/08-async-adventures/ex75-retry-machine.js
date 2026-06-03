// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 75: The Retry Machine
// MODULE: Async Adventures | TOPIC: Exponential Backoff + Error Handling
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Network calls fail. APIs go down. Real production apps don't
// give up after one failure — they retry intelligently. But they
// also don't hammer a struggling server. Exponential backoff
// waits longer between each retry, giving the system time to recover.
//
// 🎯 YOUR MISSION:
// 1) Create unreliableAPI() that fails 70% of the time (Math.random)
// 2) Create withRetry(fn, maxAttempts, baseDelayMs) wrapper function
// 3) Each retry waits baseDelay * 2^attempt milliseconds (exponential)
// 4) Log each attempt number and result
// 5) If all attempts fail, throw a final error
// 6) Test with maxAttempts = 5 and baseDelay = 100ms
//
// 💡 HINT: await sleep(baseDelay * Math.pow(2, attemptNumber))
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

// Simulates a flaky API that fails 70% of the time
async function unreliableAPI() {
  await sleep(100); // simulate network latency

  if (Math.random() < 0.7) {
    throw new Error("API Error: 503 Service Temporarily Unavailable");
  }

  return {
    status: "ok",
    data: { userId: 7, name: "Morgan", balance: 1042.50 }
  };
}

// Retry wrapper with exponential backoff
async function withRetry(fn, maxAttempts = 5, baseDelayMs = 100) {
  let lastError;

  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      console.log(`🔄 Attempt ${attempt}/${maxAttempts}...`);
      const result = await fn();
      console.log(`✅ Success on attempt ${attempt}!`);
      return result;
    } catch (err) {
      lastError = err;
      console.log(`❌ Attempt ${attempt} failed: ${err.message}`);

      if (attempt < maxAttempts) {
        const delay = baseDelayMs * Math.pow(2, attempt - 1);
        console.log(`   ⏳ Waiting ${delay}ms before retry...`);
        await sleep(delay);
      }
    }
  }

  // All attempts exhausted
  throw new Error(`All ${maxAttempts} attempts failed. Last error: ${lastError.message}`);
}

// ── DEMO ───────────────────────────────────────────────
async function main() {
  console.log("🤖 RETRY MACHINE — testing unreliable API\n");
  const start = Date.now();

  try {
    const result = await withRetry(unreliableAPI, 5, 100);
    console.log("\n📦 Final result:", result.data);
  } catch (finalErr) {
    console.error("\n💀 All retries exhausted:", finalErr.message);
  }

  const elapsed = ((Date.now() - start) / 1000).toFixed(2);
  console.log(`\nTotal time: ${elapsed}s`);
}

main();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Exponential backoff — delays grow as 100ms, 200ms, 400ms, 800ms... preventing server overload
// ✅ Retry wrapper pattern — separates retry logic from the business function (reusable!)
// ✅ Re-throw after exhaustion — always surface a clear error if all retries fail
//
// 🔗 BUILDS ON: Exercise 72 — async error handling with try/catch
// 🚀 NEXT: Exercise 76 — The Loading Spinner
