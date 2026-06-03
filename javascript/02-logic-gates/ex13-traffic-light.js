// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 13: The Traffic Light
// MODULE: Logic Gates | TOPIC: switch statement
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're programming the logic for SmartFlow, an AI-assisted traffic management
// system being piloted in a smart city. Given the current light color, the system
// broadcasts precise instructions to connected vehicles. This intersection is special
// — it has 5 possible states, including a rare flashing yellow mode for emergencies.
//
// 🎯 YOUR MISSION:
// 1) Use a switch statement on a lightColor variable
// 2) Handle these 5 cases:
//    - "red" → "🔴 STOP. Do not proceed."
//    - "green" → "🟢 GO. Intersection is clear."
//    - "yellow" → "🟡 SLOW DOWN. Prepare to stop."
//    - "flashing-yellow" → "⚠️ CAUTION. Proceed slowly — check for cross traffic."
//    - default → "🔧 UNKNOWN SIGNAL. Manual control required."
// 3) Test all 5 cases
//
// 💡 HINT: Look up "JavaScript switch statement" — don't forget the break keyword
//    at the end of each case, or cases will "fall through"!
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
// function trafficLight(lightColor) {
//   console.log(`Signal: "${lightColor}"`);
//
//   switch (lightColor) {
//     case "red":
//       console.log("🔴 STOP. Do not proceed.");
//       break;
//
//     case "green":
//       console.log("🟢 GO. Intersection is clear.");
//       break;
//
//     case "yellow":
//       console.log("🟡 SLOW DOWN. Prepare to stop.");
//       break;
//
//     case "flashing-yellow":
//       console.log("⚠️  CAUTION. Proceed slowly — check for cross traffic.");
//       break;
//
//     default:
//       console.log("🔧 UNKNOWN SIGNAL. Manual control required.");
//   }
//   console.log("─".repeat(40));
// }
//
// trafficLight("red");
// trafficLight("green");
// trafficLight("yellow");
// trafficLight("flashing-yellow");
// trafficLight("purple"); // triggers default
//
// // BONUS: Fall-through example (intentional)
// // switch ("red") {
// //   case "red":
// //   case "yellow":
// //     console.log("Don't go!"); // runs for BOTH red and yellow
// //     break;
// //   case "green":
// //     console.log("Go!");
// //     break;
// // }
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ switch statement — cleaner than long if/else chains when matching one value to many cases
// ✅ break keyword — stops execution from "falling through" to the next case
// ✅ default — catches any value not matched by a case (like else in if/else)
// ✅ Fall-through (intentional) — omitting break makes multiple cases share one outcome
//
// 🔗 BUILDS ON: Exercise 11-12 — conditional logic
// 🚀 NEXT: Exercise 14 — The Treasure Map
