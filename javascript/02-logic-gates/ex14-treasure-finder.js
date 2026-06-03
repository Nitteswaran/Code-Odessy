// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 14: The Treasure Map
// MODULE: Logic Gates | TOPIC: Nested Conditions, Coordinates
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Deep in the digital jungle of the CloudRealm game, treasure is buried at
// a specific coordinate. Players move through a 10x10 grid and need live
// compass hints to guide them. Your system must tell them if they're out of
// bounds, exactly on target, or which cardinal direction to move. One wrong
// step and the quicksand gets them.
//
// 🎯 YOUR MISSION:
// 1) The treasure is buried at: treasureX = 5, treasureY = 8
// 2) The valid map is: x and y between 0 and 10 (inclusive)
// 3) Set myX and myY to any values to test
// 4) Check in this order:
//    a) If off the map entirely → "💀 You fell off the edge!"
//    b) If exact match → "💎 YOU FOUND THE TREASURE!"
//    c) If on map but not there → give directional hints (North/South/East/West)
// 5) Test at least 4 positions
//
// 💡 HINT: Use nested if/else — check bounds FIRST, then exact match, then direction.
//    You can combine hints: "Go North and East."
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
// const treasureX = 5;
// const treasureY = 8;
//
// function findTreasure(myX, myY) {
//   console.log(`📍 Your position: (${myX}, ${myY})`);
//
//   // First: check map bounds
//   if (myX < 0 || myX > 10 || myY < 0 || myY > 10) {
//     console.log("💀 You fell off the edge of the map!");
//
//   // Second: check exact match
//   } else if (myX === treasureX && myY === treasureY) {
//     console.log("💎 YOU FOUND THE TREASURE! Victory!");
//
//   // Third: on the map but not there — give directions
//   } else {
//     const hints = [];
//
//     // Y-axis: higher Y = North in this game
//     if (myY < treasureY) hints.push("North");
//     if (myY > treasureY) hints.push("South");
//
//     // X-axis: higher X = East
//     if (myX < treasureX) hints.push("East");
//     if (myX > treasureX) hints.push("West");
//
//     console.log(`🧭 Go ${hints.join(" and ")}. Keep searching!`);
//   }
//   console.log("─".repeat(35));
// }
//
// findTreasure(5, 8);    // Found!
// findTreasure(2, 3);    // Go North and East
// findTreasure(8, 10);   // Go South and West
// findTreasure(-1, 5);   // Off the map
// findTreasure(5, 5);    // Go North
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Nested conditions — checking bounds before position prevents invalid comparisons
// ✅ Collecting hints in an array — flexible way to build conditional messages
// ✅ || (logical OR) — if any bound check fails, it's off the map
// ✅ === strict equality — always use === in JavaScript, not == (avoids type coercion bugs)
//
// 🔗 BUILDS ON: Exercise 11-13 — if/else and logical operators
// 🚀 NEXT: Exercise 15 — The Fever Detector
