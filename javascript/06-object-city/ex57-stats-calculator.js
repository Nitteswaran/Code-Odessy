// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 57: The Stats Calculator
// MODULE: Object City | TOPIC: Array of Objects, Math, Sorting
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// The Stonehaven Sports League just hired you to build their analytics
// dashboard. They have eight players across the season with points,
// assists, and rebounds. They want: team averages for every stat,
// a composite MVP formula to crown the best player, and a list of
// underperformers to give extra coaching attention.
//
// 🎯 YOUR MISSION:
// 1) Create 8 players: [{name, points, assists, rebounds}]
// 2) Calculate the average for each stat across all players
// 3) Find the MVP using composite score: (points*2 + assists + rebounds)
//    — use reduce() to find the player with the highest score
// 4) Flag below-average players: ALL three stats below their averages
// 5) Print a full stats table with averages row at the bottom
//
// 💡 HINT: Compute averages first, then reference them in subsequent
//    filter/reduce steps. Keep averages in a plain object for clarity.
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

const players = [
  { name: "Zara",    points: 28, assists: 7,  rebounds: 5  },
  { name: "Kael",    points: 14, assists: 12, rebounds: 8  },
  { name: "Lyria",   points: 22, assists: 4,  rebounds: 11 },
  { name: "Damon",   points: 8,  assists: 3,  rebounds: 4  },
  { name: "Sera",    points: 31, assists: 9,  rebounds: 6  },
  { name: "Torin",   points: 17, assists: 6,  rebounds: 14 },
  { name: "Nyx",     points: 11, assists: 2,  rebounds: 3  },
  { name: "Cael",    points: 25, assists: 8,  rebounds: 9  },
];

const count = players.length;

// ─── Step 1: Compute averages ──────────────────────────────────────────
// Sum each stat with reduce(), then divide by count
const averages = {
  points:   players.reduce((sum, p) => sum + p.points,   0) / count,
  assists:  players.reduce((sum, p) => sum + p.assists,  0) / count,
  rebounds: players.reduce((sum, p) => sum + p.rebounds, 0) / count,
};

// ─── Step 2: Find MVP — highest composite score ────────────────────────
const compositeScore = p => p.points * 2 + p.assists + p.rebounds;

const mvp = players.reduce((best, player) =>
  compositeScore(player) > compositeScore(best) ? player : best
);

// ─── Step 3: Find below-average players (ALL stats below average) ───────
const belowAverage = players.filter(p =>
  p.points   < averages.points   &&
  p.assists  < averages.assists  &&
  p.rebounds < averages.rebounds
);

// ─── Step 4: Print full stats table ────────────────────────────────────
const pad = (s, n) => String(s).padEnd(n);
const num = (n, w)  => String(typeof n === "number" ? n.toFixed(1) : n).padStart(w);

console.log("╔══════════════════════════════════════════════════════╗");
console.log("║          STONEHAVEN SPORTS LEAGUE — STATS            ║");
console.log("╠══════════╦══════════╦══════════╦══════════╦══════════╣");
console.log("║  Player  ║  Points  ║  Assists ║ Rebounds ║  Score   ║");
console.log("╠══════════╬══════════╬══════════╬══════════╬══════════╣");

// Sort by composite score descending for the table
const sorted = [...players].sort((a, b) => compositeScore(b) - compositeScore(a));
sorted.forEach(p => {
  const isMvp = p === mvp ? " ★" : "  ";
  const isBad = belowAverage.includes(p) ? " ↓" : "  ";
  console.log(
    `║ ${pad(p.name, 8)} ║ ${num(p.points, 7)}  ║ ${num(p.assists, 7)}  ║ ${num(p.rebounds, 7)}  ║ ${num(compositeScore(p), 7)}${isMvp}║`
  );
});

console.log("╠══════════╬══════════╬══════════╬══════════╬══════════╣");
console.log(
  `║ ${pad("AVERAGE", 8)} ║ ${num(averages.points, 7)}  ║ ${num(averages.assists, 7)}  ║ ${num(averages.rebounds, 7)}  ║          ║`
);
console.log("╚══════════╩══════════╩══════════╩══════════╩══════════╝");

console.log(`\n★  MVP: ${mvp.name} (composite score: ${compositeScore(mvp)})`);

if (belowAverage.length > 0) {
  console.log(`\n↓  Below-average in ALL stats (${belowAverage.length} player${belowAverage.length > 1 ? "s" : ""}):`);
  belowAverage.forEach(p =>
    console.log(`   ${p.name} — ${p.points}pts / ${p.assists}ast / ${p.rebounds}reb`)
  );
} else {
  console.log("\n  No players below average in all three stats.");
}

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Aggregating array-of-objects — reduce with a numeric accumulator on
//    a specific field (p.points) is the standard pattern for computing
//    column-level statistics on tabular data
// ✅ Composite scoring formulas — combining multiple fields into a single
//    number allows ranking by a multi-factor metric with reduce(max)
// ✅ Object.values() and reduce for averages — computing stats across
//    different keys follows the same pattern; reuse functions where possible
//
// 🔗 BUILDS ON: Exercise 56 — Object Transformer (reduce() for data structures)
// 🚀 NEXT: Exercise 58 — The Config Manager (deep merge, recursive functions)
