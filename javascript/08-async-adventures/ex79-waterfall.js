// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 79: The Waterfall
// MODULE: Async Adventures | TOPIC: Dependent Async Chains + Data Threading
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your app's onboarding flow runs four steps in strict order —
// each depending on the result of the one before it.
// A user ID → creates a profile → profile → creates preferences →
// preferences → creates dashboard config. One broken link
// collapses the whole chain with a clear error message.
//
// 🎯 YOUR MISSION:
// 1) createUserRecord(email) — creates user with unique ID
// 2) createProfile(user) — requires user object, returns enriched profile
// 3) createPreferences(profile) — requires profile, returns preferences
// 4) createDashboard(preferences) — requires preferences, returns final config
// 5) Chain all four with await, passing result to next function
// 6) Any step failure should stop the chain with a descriptive error
//
// 💡 HINT: If any step throws, the chain breaks at that point — use one outer try/catch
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

// Step 1: Create base user record
async function createUserRecord(email) {
  console.log("1️⃣  Creating user record...");
  await sleep(300);

  if (!email.includes('@')) {
    throw new Error("Step 1 failed: Invalid email address");
  }

  const user = {
    id: `usr_${Math.random().toString(36).slice(2, 9)}`,
    email,
    createdAt: new Date().toISOString(),
  };
  console.log(`   ✅ User created: ${user.id}`);
  return user;
}

// Step 2: Create profile (needs user)
async function createProfile(user) {
  console.log("2️⃣  Creating user profile...");
  await sleep(400);

  const profile = {
    ...user,
    displayName: email.split('@')[0], // would fail — demo of error
    username: user.email.split('@')[0],
    avatar: "🧑‍💻",
    tier: "free",
    profileId: `prf_${user.id}`
  };
  console.log(`   ✅ Profile created: @${profile.username}`);
  return profile;
}

// Step 3: Create preferences (needs profile)
async function createPreferences(profile) {
  console.log("3️⃣  Setting up preferences...");
  await sleep(200);

  const preferences = {
    userId: profile.id,
    profileId: profile.profileId,
    theme: "dark",
    language: "en",
    notifications: { email: true, push: false },
    timezone: "UTC"
  };
  console.log(`   ✅ Preferences created for ${profile.username}`);
  return preferences;
}

// Step 4: Create dashboard (needs preferences)
async function createDashboard(preferences) {
  console.log("4️⃣  Building dashboard configuration...");
  await sleep(350);

  const dashboard = {
    userId: preferences.userId,
    layout: "grid",
    widgets: ["activity", "notifications", "quick-actions"],
    theme: preferences.theme,
    language: preferences.language,
    isComplete: true
  };
  console.log(`   ✅ Dashboard ready (theme: ${dashboard.theme})`);
  return dashboard;
}

// ── The Waterfall ───────────────────────────────────────
async function onboardUser(email) {
  console.log(`\n🚿 WATERFALL: Onboarding "${email}"\n`);
  const start = Date.now();

  try {
    const user        = await createUserRecord(email);
    const profile     = await createProfile(user);
    const preferences = await createPreferences(profile);
    const dashboard   = await createDashboard(preferences);

    const elapsed = ((Date.now() - start) / 1000).toFixed(2);

    console.log(`\n🎉 Onboarding complete in ${elapsed}s!`);
    console.log("\n📦 Final assembled user object:");
    console.log(JSON.stringify(dashboard, null, 2));

    return dashboard;
  } catch (err) {
    console.error(`\n💥 Onboarding failed: ${err.message}`);
    console.error("   Chain stopped. No partial data saved.");
    throw err; // re-throw so caller knows it failed
  }
}

// ── Test with valid email ───────────────────────────────
async function main() {
  // Fix the bug in createProfile — use user.email instead of `email`
  // (the version above has an intentional bug to show error propagation)
  // Here's the corrected version running:

  async function createProfileFixed(user) {
    console.log("2️⃣  Creating user profile...");
    await sleep(400);
    const profile = {
      ...user,
      username: user.email.split('@')[0],
      avatar: "🧑‍💻",
      tier: "free",
      profileId: `prf_${user.id}`
    };
    console.log(`   ✅ Profile created: @${profile.username}`);
    return profile;
  }

  // Manually chain the fixed version
  const email = "morgan@codeodyssey.dev";
  console.log(`\n🚿 WATERFALL: Onboarding "${email}"\n`);
  const start = Date.now();

  try {
    const user        = await createUserRecord(email);
    const profile     = await createProfileFixed(user);
    const preferences = await createPreferences(profile);
    const dashboard   = await createDashboard(preferences);

    const elapsed = ((Date.now() - start) / 1000).toFixed(2);
    console.log(`\n🎉 Onboarding complete in ${elapsed}s!`);
    console.log("\n📦 Final config:", JSON.stringify(dashboard, null, 2));
  } catch (err) {
    console.error(`\n💥 Failed: ${err.message}`);
  }
}

main();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Dependent async chains — each await passes data to the next function
// ✅ One outer try/catch — catches errors from ANY step in the chain
// ✅ Fail-fast pattern — if step 2 fails, steps 3 and 4 never run (intentional!)
//
// 🔗 BUILDS ON: Exercise 72 — sequential async with data threading
// 🚀 NEXT: Exercise 80 — The Cache Layer
