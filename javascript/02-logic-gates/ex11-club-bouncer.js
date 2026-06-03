// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 11: The Club Bouncer
// MODULE: Logic Gates | TOPIC: if/else, Logical AND (&&)
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're the bouncer at an exclusive underground club in Neo-Tokyo. The line
// stretches around the block, but your job is simple: no exceptions, no excuses.
// Entry requires TWO conditions — both must be true simultaneously. The person
// must be 18 or older AND must have a valid ID. If either condition fails,
// they don't get in, and you tell them exactly why.
//
// 🎯 YOUR MISSION:
// 1) Declare variables: age = 17, hasID = true
// 2) Write an if/else using && (AND) — both conditions must pass
// 3) Log: "✅ Welcome in!" or "🚫 Entry denied: [specific reason]"
// 4) Test with at least 3 different combinations:
//    - age 17, hasID true → denied (too young)
//    - age 21, hasID false → denied (no ID)
//    - age 21, hasID true → welcome
//
// 💡 HINT: Look up "JavaScript logical operators" — && means both must be true,
//    || means at least one must be true. Real engineers look things up — that's not cheating.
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
// function checkEntry(age, hasID) {
//   if (age >= 18 && hasID) {
//     console.log("✅ Welcome in! Enjoy the night.");
//   } else if (age < 18 && !hasID) {
//     console.log("🚫 Entry denied: Too young AND no valid ID.");
//   } else if (age < 18) {
//     console.log(`🚫 Entry denied: Must be 18+. You are ${age}.`);
//   } else {
//     console.log("🚫 Entry denied: No valid ID presented.");
//   }
// }
//
// console.log("--- Test 1: age 17, hasID true ---");
// checkEntry(17, true);
//
// console.log("--- Test 2: age 21, hasID false ---");
// checkEntry(21, false);
//
// console.log("--- Test 3: age 21, hasID true ---");
// checkEntry(21, true);
//
// console.log("--- Test 4: age 15, hasID false ---");
// checkEntry(15, false);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ if/else — branching logic based on a boolean condition
// ✅ && (logical AND) — both sides must be true for the whole expression to be true
// ✅ ! (logical NOT) — flips a boolean (!true = false, !false = true)
// ✅ else if chains — check multiple conditions in sequence, only the first match runs
//
// 🔗 BUILDS ON: Starting fresh in Module 02!
// 🚀 NEXT: Exercise 12 — The Password Strength Checker
