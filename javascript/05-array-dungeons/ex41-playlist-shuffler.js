// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 41: The Playlist Shuffler
// MODULE: Array Dungeons | TOPIC: Arrays, Math.random(), Algorithms
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// BeatStream's shuffle feature was getting complaints: users kept hearing the
// same songs at the start after shuffling. The bug? They were using a naive
// sort-based shuffle that's statistically biased. You've been called in to
// implement the Fisher-Yates algorithm — the industry standard for truly
// unbiased random shuffling, used by Spotify and every serious music app.
//
// 🎯 YOUR MISSION:
// 1) Create an array of 8 song titles
// 2) Implement Fisher-Yates shuffle:
//    - Loop backward from the last index to index 1
//    - Pick a random index between 0 and i (inclusive)
//    - Swap the element at i with the element at the random index
// 3) Show the original array vs the shuffled result
// 4) Run it 3 times to show different results each time
//
// 💡 HINT: A swap requires a temporary variable: let temp = arr[i]; arr[i] = arr[j]; arr[j] = temp;
//    Or use destructuring: [arr[i], arr[j]] = [arr[j], arr[i]].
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
// const playlist = [
//   "Neon Gravity",
//   "Clockwork Soul",
//   "Midnight Algorithm",
//   "Electric Tide",
//   "Binary Sunset",
//   "Pulse of the Grid",
//   "Chrome Horizon",
//   "Quantum Drift",
// ];
//
// function fisherYatesShuffle(arr) {
//   // Work on a COPY so we don't mutate the original
//   const shuffled = [...arr];
//
//   // Loop backward from last element to index 1
//   for (let i = shuffled.length - 1; i > 0; i--) {
//     // Pick a random index from 0 to i (inclusive)
//     const j = Math.floor(Math.random() * (i + 1));
//
//     // Swap elements at i and j using destructuring
//     [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
//   }
//
//   return shuffled;
// }
//
// console.log("🎵 BEATSTREAM PLAYLIST SHUFFLER");
// console.log("─".repeat(35));
// console.log("Original:", playlist.join(", "));
// console.log("─".repeat(35));
//
// for (let run = 1; run <= 3; run++) {
//   const shuffled = fisherYatesShuffle(playlist);
//   console.log(`Shuffle ${run}: ${shuffled.join(", ")}`);
// }
//
// // WHY NOT arr.sort(() => Math.random() - 0.5)?
// // That naive approach gives biased results — not all permutations are equally likely.
// // Fisher-Yates guarantees every permutation has equal probability.
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Fisher-Yates shuffle — the statistically correct way to shuffle an array in O(n)
// ✅ Spread copy [...arr] — creates a shallow copy so we don't mutate the original
// ✅ Destructuring swap — [a[i], a[j]] = [a[j], a[i]] avoids a temp variable
// ✅ Math.floor(Math.random() * (i + 1)) — random integer from 0 to i inclusive
//
// 🔗 BUILDS ON: Starting fresh in Module 05!
// 🚀 NEXT: Exercise 42 — The Leaderboard Sorter
