// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 17: The Rock Paper Scissors Judge
// MODULE: Logic Gates | TOPIC: Nested if/else, Logical Operators
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the automated referee system for the World RPS Championship —
// a fiercely competitive tournament where accusations of bias have plagued
// human judges for years. Two players submit their choices simultaneously.
// Your judge function must be completely impartial, handle every possible
// combination, and detect draws without hesitation. The championship depends on it.
//
// 🎯 YOUR MISSION:
// 1) Declare: player1 = "rock", player2 = "scissors"
// 2) Write if/else logic to handle all possible combinations
// 3) Log: "⚔️  Player 1 wins!" / "⚔️  Player 2 wins!" / "🤝 It's a draw!"
// 4) Test at least 3 different combinations
//
// 💡 HINT: There are 9 total combinations (3×3). Start with the draw case,
//    then list Player 1's 3 wins. Everything else is Player 2 winning.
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
// function judgeRPS(player1, player2) {
//   console.log(`Player 1: ${player1} | Player 2: ${player2}`);
//
//   // Draw check: same choice
//   if (player1 === player2) {
//     console.log("🤝 It's a draw!");
//
//   // Player 1 wins conditions (3 possible winning combos)
//   } else if (
//     (player1 === "rock"     && player2 === "scissors") ||
//     (player1 === "scissors" && player2 === "paper")    ||
//     (player1 === "paper"    && player2 === "rock")
//   ) {
//     console.log("⚔️  Player 1 wins!");
//
//   // All remaining cases = Player 2 wins
//   } else {
//     console.log("⚔️  Player 2 wins!");
//   }
//   console.log("─".repeat(35));
// }
//
// judgeRPS("rock",     "scissors"); // P1 wins
// judgeRPS("scissors", "paper");    // P1 wins
// judgeRPS("paper",    "rock");     // P1 wins
// judgeRPS("rock",     "paper");    // P2 wins
// judgeRPS("scissors", "rock");     // P2 wins
// judgeRPS("rock",     "rock");     // Draw
// judgeRPS("paper",    "paper");    // Draw
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Nested logical operators — combining && and || in one condition (use parentheses!)
// ✅ Exhaustive coverage — thinking through ALL possible cases (9 combos → 3 groups)
// ✅ Precedence: && binds tighter than || — so (a && b) || (c && d) works as expected
// ✅ Else as a catch-all — once you've handled draw + P1-wins, else = P2-wins (clean!)
//
// 🔗 BUILDS ON: Exercise 11 — &&, || operators
// 🚀 NEXT: Exercise 18 — The Loan Approver
