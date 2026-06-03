// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 16: The Discount Calculator
// MODULE: Logic Gates | TOPIC: if/else, Arithmetic, String Comparison
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're coding the checkout system for LoyaltyVault, a premium retail program
// where customers earn tier status through their spending. Different tiers unlock
// different discounts. The register must calculate the discounted price and clearly
// show the customer exactly how much they saved — no rounding tricks allowed.
//
// 🎯 YOUR MISSION:
// 1) Variables: price = 120, tier = "gold"
// 2) Apply the right discount based on tier:
//    - "bronze"   → 5% off
//    - "silver"   → 10% off
//    - "gold"     → 20% off
//    - "platinum" → 30% off
//    - anything else → 0% (no discount)
// 3) Calculate: discountAmount and finalPrice
// 4) Log: "🏷️ Gold discount: $24.00 off → Final price: $96.00"
//
// 💡 HINT: Discount amount = price * (discountPercent / 100).
//    Use .toFixed(2) to format currency. String comparison is case-sensitive!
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
// function applyDiscount(price, tier) {
//   let discountPercent;
//
//   // Using if/else — could also use switch (try it as a bonus!)
//   if (tier === "bronze") {
//     discountPercent = 5;
//   } else if (tier === "silver") {
//     discountPercent = 10;
//   } else if (tier === "gold") {
//     discountPercent = 20;
//   } else if (tier === "platinum") {
//     discountPercent = 30;
//   } else {
//     discountPercent = 0;
//   }
//
//   const discountAmount = price * (discountPercent / 100);
//   const finalPrice = price - discountAmount;
//
//   const tierLabel = tier.charAt(0).toUpperCase() + tier.slice(1);
//
//   if (discountPercent > 0) {
//     console.log(`🏷️  ${tierLabel} discount (${discountPercent}%): $${discountAmount.toFixed(2)} off → Final price: $${finalPrice.toFixed(2)}`);
//   } else {
//     console.log(`❌ No discount for tier "${tier}" — Full price: $${price.toFixed(2)}`);
//   }
// }
//
// applyDiscount(120, "bronze");    // 5% → $6 off → $114
// applyDiscount(120, "silver");    // 10% → $12 off → $108
// applyDiscount(120, "gold");      // 20% → $24 off → $96
// applyDiscount(120, "platinum");  // 30% → $36 off → $84
// applyDiscount(120, "none");      // No discount
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ String comparison — === is case-sensitive ("Gold" !== "gold")
// ✅ Percentage arithmetic — price * (percent / 100) is the standard formula
// ✅ .toFixed(2) — essential for currency formatting (avoids floating point weirdness)
// ✅ Encapsulating in a function — makes code reusable and testable with different inputs
//
// 🔗 BUILDS ON: Exercise 13 — switch (alternative approach to try here!)
// 🚀 NEXT: Exercise 17 — The Rock Paper Scissors Judge
