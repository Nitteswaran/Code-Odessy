// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 39: The Function Chain
// MODULE: Function Workshop | TOPIC: Function Composition, Chaining
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// ContentGuard is an AI content moderation pipeline. Raw text submitted by users
// is toxic — full of HTML tags, erratic whitespace, mixed case, banned words,
// and essays that could crash a database. Before storing anything, the text must
// pass through five sanitization stages in sequence. Each stage is a pure function.
// The pipeline composes them into one clean pass.
//
// 🎯 YOUR MISSION:
// 1) Write these 5 pure functions, each taking a string and returning a string:
//    - stripHtml(text) — remove any <tag> patterns
//    - trimSpaces(text) — trim leading/trailing and collapse multiple spaces
//    - normalizeCase(text) — convert to lowercase
//    - censorWords(text) — replace "spam", "hack", "virus" with "***"
//    - truncate(text) — cut to 80 characters max, add "..." if truncated
// 2) Write compose(fns) that takes an array of functions and runs them in order
// 3) Run a messy input through the full pipeline
// 4) Log each intermediate step
//
// 💡 HINT: compose(fns) should reduce the fns array, passing the output of each
//    function as the input to the next. Look up "function composition JavaScript".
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
// // Stage 1: Strip HTML tags using a regex
// function stripHtml(text) {
//   return text.replace(/<[^>]*>/g, "");
// }
//
// // Stage 2: Trim ends + collapse multiple spaces into one
// function trimSpaces(text) {
//   return text.trim().replace(/\s+/g, " ");
// }
//
// // Stage 3: Normalize to lowercase
// function normalizeCase(text) {
//   return text.toLowerCase();
// }
//
// // Stage 4: Censor specific bad words
// function censorWords(text) {
//   return text
//     .replace(/\bspam\b/gi, "***")
//     .replace(/\bhack\b/gi,  "***")
//     .replace(/\bvirus\b/gi, "***");
// }
//
// // Stage 5: Truncate to 80 chars
// function truncate(text, limit = 80) {
//   return text.length > limit ? text.slice(0, limit) + "..." : text;
// }
//
// // Compose: pipe value through an array of functions left-to-right
// function compose(fns) {
//   return function(input) {
//     return fns.reduce((value, fn) => fn(value), input);
//   };
// }
//
// // Build the pipeline
// const sanitize = compose([stripHtml, trimSpaces, normalizeCase, censorWords, truncate]);
//
// // Messy input
// const dirty = `  <b>CLICK HERE</b>   This is a <em>SPAM</em> message trying to hack
//                  your system with a VIRUS. Buy now!!!   `;
//
// console.log("🔧 CONTENT MODERATION PIPELINE");
// console.log("─".repeat(40));
// console.log("Input:  ", dirty.trim());
// console.log("─".repeat(40));
//
// // Show each stage
// let stage = dirty;
// [stripHtml, trimSpaces, normalizeCase, censorWords, truncate].forEach((fn, i) => {
//   stage = fn(stage);
//   console.log(`Stage ${i + 1} (${fn.name}): "${stage}"`);
// });
//
// console.log("\n✅ Final:", sanitize(dirty));
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Pure functions — each stage has no side effects; same input always gives same output
// ✅ Function composition — chaining transformations where each output feeds the next input
// ✅ .reduce() for pipelines — reduce(fns, (value, fn) => fn(value), input) is elegant
// ✅ fn.name — functions in JS have a .name property equal to their declaration name
//
// 🔗 BUILDS ON: Exercise 38 — higher-order functions
// 🚀 NEXT: Exercise 40 — The Recursion Ladder
