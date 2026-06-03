// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 42: The Leaderboard Sorter
// MODULE: Array Dungeons | TOPIC: sort(), Comparison Functions, slice()
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// ArenaX hosts live competitive gaming tournaments with millions of viewers.
// After every round, the leaderboard refreshes in real-time. Players with
// the highest scores appear first. The top three get special medals displayed
// on their profiles. Ties are sorted alphabetically by name to keep things fair.
// Your sort must be flawless — every second of downtime costs money.
//
// 🎯 YOUR MISSION:
// 1) Create an array of 8 player objects with {name, score}
// 2) Sort by score descending (highest first), with alphabetical tiebreaking
// 3) Print the top 3 players with 🥇 🥈 🥉 medals
// 4) Print the remaining players with their rank numbers (4th, 5th, etc.)
//
// 💡 HINT: Array .sort() takes a comparator function: (a, b) => b.score - a.score
//    returns positive when b > a, which puts b first (descending order).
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
// const players = [
//   { name: "ZeroGrav",  score: 8450 },
//   { name: "PixelWolf", score: 9200 },
//   { name: "NeonBlade", score: 7800 },
//   { name: "ArcLight",  score: 9200 }, // Tied with PixelWolf — alphabetical tiebreak
//   { name: "DataViper", score: 6500 },
//   { name: "IronQuill", score: 8450 }, // Tied with ZeroGrav
//   { name: "SolarFang", score: 5100 },
//   { name: "CyberMoth", score: 7100 },
// ];
//
// // Sort: by score descending, then by name ascending (tiebreak)
// const sorted = [...players].sort((a, b) => {
//   if (b.score !== a.score) return b.score - a.score; // Higher score first
//   return a.name.localeCompare(b.name);               // Alphabetical tiebreak
// });
//
// const medals = ["🥇", "🥈", "🥉"];
//
// console.log("🏆 ARENAХ LIVE LEADERBOARD");
// console.log("─".repeat(35));
//
// sorted.forEach((player, index) => {
//   const rank = index + 1;
//   if (rank <= 3) {
//     // Top 3 get medals
//     console.log(`${medals[index]}  ${player.name.padEnd(12)} ${player.score.toLocaleString()} pts`);
//   } else {
//     // Rest get rank number
//     console.log(`${rank}th ${player.name.padEnd(12)} ${player.score.toLocaleString()} pts`);
//   }
// });
//
// // BONUS: Top 3 only using slice
// console.log("\n🏆 Podium only:");
// sorted.slice(0, 3).forEach((p, i) => console.log(`  ${medals[i]} ${p.name}`));
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ sort() comparator — (a, b) => b.score - a.score sorts numbers descending
// ✅ Multi-criteria sort — chain conditions: sort by score first, then by name
// ✅ .localeCompare() — the correct way to compare strings alphabetically (handles accents etc.)
// ✅ .slice(0, 3) — extracts the first 3 elements without modifying the original array
//
// 🔗 BUILDS ON: Exercise 41 — arrays and copying
// 🚀 NEXT: Exercise 43 — The Duplicate Remover
