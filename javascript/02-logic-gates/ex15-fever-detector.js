// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 15: The Fever Detector
// MODULE: Logic Gates | TOPIC: else if chains, Number Ranges
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're coding the triage terminal for MedStation Alpha, a field hospital
// deployed during a disaster response. Nurses are overwhelmed. Your automated
// intake system reads a patient's body temperature and immediately categorizes
// their condition — so nurses can prioritize the critical cases first and
// stop manually reviewing every single number.
//
// 🎯 YOUR MISSION:
// 1) Start with: tempCelsius = 38.9
// 2) Build an else-if chain covering ALL these ranges:
//    < 36.0       → "🔵 Hypothermia" — "Warm the patient immediately."
//    36.0 - 37.5  → "🟢 Normal" — "No action required."
//    37.6 - 38.0  → "🟡 Slight Fever" — "Monitor closely. Fluids recommended."
//    38.1 - 39.0  → "🟠 Fever" — "Administer antipyretics."
//    39.1 - 40.0  → "🔴 High Fever" — "Priority care needed. Alert doctor."
//    > 40.0       → "🚨 Critical" — "EMERGENCY. Immediate intervention required."
// 3) Log the category and recommendation
//
// 💡 HINT: Order matters in else-if chains! Check the most extreme cases or use
//    clear range comparisons like (temp >= 37.6 && temp <= 38.0).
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
// function triagePatient(tempCelsius) {
//   let category, recommendation;
//
//   if (tempCelsius < 36.0) {
//     category = "🔵 Hypothermia";
//     recommendation = "Warm the patient immediately.";
//   } else if (tempCelsius <= 37.5) {
//     category = "🟢 Normal";
//     recommendation = "No action required.";
//   } else if (tempCelsius <= 38.0) {
//     category = "🟡 Slight Fever";
//     recommendation = "Monitor closely. Fluids recommended.";
//   } else if (tempCelsius <= 39.0) {
//     category = "🟠 Fever";
//     recommendation = "Administer antipyretics.";
//   } else if (tempCelsius <= 40.0) {
//     category = "🔴 High Fever";
//     recommendation = "Priority care needed. Alert doctor.";
//   } else {
//     category = "🚨 Critical";
//     recommendation = "EMERGENCY. Immediate intervention required.";
//   }
//
//   console.log(`🌡️  Temperature: ${tempCelsius}°C`);
//   console.log(`    Status: ${category}`);
//   console.log(`    Action: ${recommendation}`);
//   console.log("─".repeat(45));
// }
//
// triagePatient(35.2);  // Hypothermia
// triagePatient(36.8);  // Normal
// triagePatient(37.8);  // Slight Fever
// triagePatient(38.9);  // Fever
// triagePatient(39.7);  // High Fever
// triagePatient(41.2);  // Critical
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ else if chains — once a condition matches, the rest are skipped (important for ranges!)
// ✅ Range logic shortcut — after checking < 36, you know temp >= 36, so just check <= 37.5
// ✅ let vs const — use let when the variable will be assigned later in conditional branches
// ✅ Readable code — extracting values to named variables (category, recommendation) beats long log calls
//
// 🔗 BUILDS ON: Exercise 11-14 — conditional logic patterns
// 🚀 NEXT: Exercise 16 — The Discount Calculator
