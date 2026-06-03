// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 12: The Password Strength Checker
// MODULE: Logic Gates | TOPIC: if/else if, String Methods, Conditions
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the security layer for Vault, a new password manager app.
// Users submit passwords during registration, and your system must rate them
// before allowing signup. Too many users pick "123456" — your checker will
// shame them out of it. Security starts here.
//
// 🎯 YOUR MISSION:
// 1) Test password: "Hello123"
// 2) Check three properties: length, hasNumber, hasUppercase
// 3) Rate the password:
//    - Weak: under 6 characters
//    - Medium: 6-10 characters OR contains a number
//    - Strong: 10+ characters AND contains a number AND has an uppercase letter
// 4) Log the rating with an emoji and a short recommendation
//
// 💡 HINT: To check if a string contains a digit, look up "JavaScript test method regex"
//    or loop through characters checking if the char is >= "0" && <= "9".
//    Real engineers look things up — that's not cheating.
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
// function checkPassword(password) {
//   const length = password.length;
//
//   // /[0-9]/ is a regex pattern — tests if any digit exists in the string
//   const hasNumber = /[0-9]/.test(password);
//
//   // /[A-Z]/ tests if any uppercase letter exists
//   const hasUppercase = /[A-Z]/.test(password);
//
//   let rating, advice;
//
//   if (length < 6) {
//     rating = "🔴 Weak";
//     advice = "Use at least 6 characters.";
//   } else if (length >= 10 && hasNumber && hasUppercase) {
//     rating = "🟢 Strong";
//     advice = "Excellent! Your password is strong.";
//   } else if (length >= 6 || hasNumber) {
//     rating = "🟡 Medium";
//     advice = "Add length, numbers, and uppercase to reach Strong.";
//   } else {
//     rating = "🟡 Medium";
//     advice = "Getting there — keep improving it.";
//   }
//
//   console.log(`Password: "${password}"`);
//   console.log(`Length: ${length} | Has Number: ${hasNumber} | Has Uppercase: ${hasUppercase}`);
//   console.log(`Rating: ${rating}`);
//   console.log(`Advice: ${advice}`);
//   console.log("─".repeat(40));
// }
//
// checkPassword("hi");           // Weak
// checkPassword("Hello123");     // Medium → has uppercase + number but < 10 chars
// checkPassword("Tr0ub4dor&3"); // Strong → 11 chars, number, uppercase
// checkPassword("password");     // Medium → 8 chars, no number, no uppercase
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ else if chains — test multiple conditions in priority order
// ✅ regex .test() — /pattern/.test(str) returns true if pattern is found
// ✅ Boolean variables — hasNumber, hasUppercase make conditions readable
// ✅ Complex conditions — combining &&, || with parentheses for correct logic
//
// 🔗 BUILDS ON: Exercise 11 — if/else and boolean logic
// 🚀 NEXT: Exercise 13 — The Traffic Light
