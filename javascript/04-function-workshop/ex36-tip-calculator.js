// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 36: The Tip Calculator
// MODULE: Function Workshop | TOPIC: Functions, Arithmetic, Rounding
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// SplitTab is a restaurant bill-splitting app that's saved countless friendships
// from the awkward "who had the salmon?" conversation. After a meal, it calculates
// the tip, the total bill, and how much each person owes — rounded to 2 decimal
// places. Because nobody wants to argue about fractions of a cent at 11pm.
//
// 🎯 YOUR MISSION:
// 1) Write a function splitBill(subtotal, tipPercent, numPeople)
// 2) Calculate inside the function:
//    - tipAmount: the dollar value of the tip
//    - totalBill: subtotal + tipAmount
//    - perPerson: totalBill / numPeople (rounded to 2 decimal places)
// 3) Return all three values as an object
// 4) Test: $85 bill, 18% tip, 4 people
// 5) Log a nicely formatted result
//
// 💡 HINT: Rounding to 2 decimal places: Math.round(value * 100) / 100
//    or parseFloat(value.toFixed(2)). Both work; know both!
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
// function splitBill(subtotal, tipPercent, numPeople) {
//   // Guard clause: can't split among 0 people
//   if (numPeople <= 0) return { error: "Number of people must be at least 1" };
//
//   const tipAmount = subtotal * (tipPercent / 100);
//   const totalBill = subtotal + tipAmount;
//   const perPerson = Math.round((totalBill / numPeople) * 100) / 100;
//
//   return {
//     tipAmount: parseFloat(tipAmount.toFixed(2)),
//     totalBill: parseFloat(totalBill.toFixed(2)),
//     perPerson,
//   };
// }
//
// function displayBill(subtotal, tipPercent, numPeople) {
//   const result = splitBill(subtotal, tipPercent, numPeople);
//   if (result.error) {
//     console.log(`❌ Error: ${result.error}`);
//     return;
//   }
//   console.log(`\n🍽️  SPLIT TAB`);
//   console.log("─".repeat(30));
//   console.log(`Subtotal:    $${subtotal.toFixed(2)}`);
//   console.log(`Tip (${tipPercent}%):   $${result.tipAmount.toFixed(2)}`);
//   console.log(`Total:       $${result.totalBill.toFixed(2)}`);
//   console.log(`─`.repeat(30));
//   console.log(`${numPeople} people → $${result.perPerson.toFixed(2)} each`);
// }
//
// displayBill(85, 18, 4);    // $85, 18%, 4 people
// displayBill(120, 20, 3);   // $120, 20%, 3 people
// displayBill(47.50, 15, 2); // $47.50, 15%, 2 people
// displayBill(60, 20, 0);    // Error case
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Math.round(x * 100) / 100 — the manual rounding trick for 2 decimal places
// ✅ Guard clause — return early if inputs are invalid (keeps the main logic clean)
// ✅ Separation of concerns — splitBill() computes, displayBill() formats (two jobs, two functions)
// ✅ .toFixed(2) — always needed for currency output to prevent "10.1" instead of "10.10"
//
// 🔗 BUILDS ON: Exercise 35 — returning objects; Exercise 16 — percentage arithmetic
// 🚀 NEXT: Exercise 37 — The Secret Counter
