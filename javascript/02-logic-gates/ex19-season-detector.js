// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 19: The Season Detector
// MODULE: Logic Gates | TOPIC: switch, Conditionals, Hemispheres
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the seasonal content system for a global weather app.
// Users in Sydney see summer content when users in London see winter content.
// The app reads the user's hemisphere setting and their current month, then
// displays the correct season. Getting this wrong means showing snowflakes
// to someone roasting on a beach in December.
//
// 🎯 YOUR MISSION:
// 1) Variables: month = 7 (July), hemisphere = "northern"
// 2) Map month to season for the northern hemisphere:
//    Dec, Jan, Feb → Winter | Mar, Apr, May → Spring
//    Jun, Jul, Aug → Summer | Sep, Oct, Nov → Autumn
// 3) If hemisphere is "southern", flip the season (Winter↔Summer, Spring↔Autumn)
// 4) Log: "🌞 In the Northern Hemisphere, July is Summer"
//
// 💡 HINT: Use a switch on month number (1-12) to get the northern season first.
//    Then use an if check on hemisphere to flip it if needed.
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
// const monthNames = ["", "January","February","March","April","May","June",
//                     "July","August","September","October","November","December"];
//
// function detectSeason(month, hemisphere) {
//   let northernSeason;
//
//   // Determine northern hemisphere season using switch with fall-through
//   switch (month) {
//     case 12: case 1: case 2:
//       northernSeason = "Winter"; break;
//     case 3:  case 4: case 5:
//       northernSeason = "Spring"; break;
//     case 6:  case 7: case 8:
//       northernSeason = "Summer"; break;
//     case 9:  case 10: case 11:
//       northernSeason = "Autumn"; break;
//     default:
//       northernSeason = "Unknown";
//   }
//
//   // Flip season for southern hemisphere
//   const flipMap = { Winter: "Summer", Summer: "Winter", Spring: "Autumn", Autumn: "Spring" };
//   const season = hemisphere === "southern" ? flipMap[northernSeason] : northernSeason;
//
//   const seasonEmojis = { Winter: "❄️ ", Spring: "🌸", Summer: "🌞", Autumn: "🍂" };
//   const hemi = hemisphere.charAt(0).toUpperCase() + hemisphere.slice(1);
//
//   console.log(`${seasonEmojis[season]} In the ${hemi} Hemisphere, ${monthNames[month]} is ${season}`);
// }
//
// detectSeason(7,  "northern");  // July = Summer north
// detectSeason(7,  "southern");  // July = Winter south
// detectSeason(12, "northern");  // December = Winter north
// detectSeason(12, "southern");  // December = Summer south
// detectSeason(4,  "northern");  // April = Spring north
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ switch fall-through — multiple cases sharing one outcome (no break between them)
// ✅ Object as a flip map — using an object to invert values (cleaner than nested if)
// ✅ Ternary for selection — condition ? valueA : valueB in assignment
// ✅ Data-driven design — storing emojis and names in objects keeps logic clean
//
// 🔗 BUILDS ON: Exercise 13 — switch fall-through technique
// 🚀 NEXT: Exercise 20 — The Zodiac Sign Finder
