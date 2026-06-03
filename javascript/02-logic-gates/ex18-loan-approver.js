// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 18: The Loan Approver
// MODULE: Logic Gates | TOPIC: Complex Boolean Logic, &&, ||
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the decision engine for Apex Bank's automated loan system.
// The bank's risk analysts have defined three approval pathways — any one of
// them is sufficient for approval. But the logic is tricky, and a mistake
// costs either a denied good customer or an approved bad loan. Build it
// carefully and test it with real profiles.
//
// 🎯 YOUR MISSION:
// 1) A loan is approved if ANY of these three conditions is met:
//    - creditScore >= 700 AND income >= 40000
//    - creditScore >= 750 (regardless of income — excellent credit)
//    - income >= 80000 (regardless of credit score — high earner)
// 2) Test these 3 profiles:
//    - Profile A: creditScore = 680, income = 45000
//    - Profile B: creditScore = 760, income = 25000
//    - Profile C: creditScore = 620, income = 90000
// 3) Log: "✅ Loan Approved — [reason]" or "❌ Loan Denied — [reason]"
//
// 💡 HINT: Use parentheses to group your conditions — && has higher precedence
//    than ||, but explicit parentheses make your intent clear.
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
// function evaluateLoan(creditScore, income) {
//   console.log(`Applicant — Credit: ${creditScore} | Income: $${income.toLocaleString()}`);
//
//   const goodCreditAndIncome = creditScore >= 700 && income >= 40000;
//   const excellentCredit     = creditScore >= 750;
//   const highEarner          = income >= 80000;
//
//   if (excellentCredit) {
//     console.log("✅ Loan Approved — Excellent credit score qualifies automatically.");
//   } else if (highEarner) {
//     console.log("✅ Loan Approved — High income qualifies automatically.");
//   } else if (goodCreditAndIncome) {
//     console.log("✅ Loan Approved — Good credit and sufficient income.");
//   } else {
//     // Explain what fell short
//     const issues = [];
//     if (creditScore < 700) issues.push(`credit score too low (${creditScore})`);
//     if (income < 40000)    issues.push(`income too low ($${income.toLocaleString()})`);
//     console.log(`❌ Loan Denied — ${issues.join(", ")}.`);
//   }
//   console.log("─".repeat(50));
// }
//
// evaluateLoan(680, 45000);  // Good credit but score < 700? Check logic!
// evaluateLoan(760, 25000);  // Excellent credit → approved
// evaluateLoan(620, 90000);  // High earner → approved
// evaluateLoan(600, 30000);  // Denied — both issues
// evaluateLoan(700, 40000);  // Edge case — exactly on the boundary
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Named boolean variables — breaking complex conditions into readable names
// ✅ OR logic with || — approval if ANY one pathway is satisfied
// ✅ AND logic with && — BOTH conditions required for one pathway
// ✅ Collecting denial reasons — building an issues array gives useful error messages
//
// 🔗 BUILDS ON: Exercise 17 — complex boolean combinations
// 🚀 NEXT: Exercise 19 — The Season Detector
