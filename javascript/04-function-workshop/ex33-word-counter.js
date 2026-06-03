// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 33: The Word Counter
// MODULE: Function Workshop | TOPIC: Functions, String Methods, Objects as Return
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building ProseCheck, a text analytics tool for writers who obsess
// over their stats (all good writers do). Given any passage, the app returns
// a complete breakdown: word count, character counts, sentence count, and
// average word length. Writers use it to track verbosity, readability, and
// whether they're finally hitting that 1,000-word daily target.
//
// 🎯 YOUR MISSION:
// 1) Write a function textAnalyzer(text) that returns an object with:
//    - wordCount: number of words
//    - charCount: total characters including spaces
//    - charNoSpaces: characters without spaces
//    - sentenceCount: number of sentences (count ., !, ?)
//    - avgWordLength: average length of words (rounded to 1 decimal)
// 2) Test it with a paragraph of your choice
// 3) Log the full report in a readable format
//
// 💡 HINT: Split by spaces for words. For sentences, count occurrences of
//    . ! ? using a regex match. For average word length, sum all word lengths
//    and divide by word count. Real engineers look things up — that's not cheating.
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
// function textAnalyzer(text) {
//   // Split into words, filtering out empty strings from multiple spaces
//   const words = text.trim().split(/\s+/).filter(w => w.length > 0);
//
//   // Count sentences: find all . ! ? characters
//   const sentences = text.match(/[.!?]/g) || [];
//
//   // Average word length: strip punctuation from words first
//   const cleanWords = words.map(w => w.replace(/[^a-zA-Z]/g, ""));
//   const totalWordLength = cleanWords.reduce((sum, w) => sum + w.length, 0);
//
//   return {
//     wordCount:     words.length,
//     charCount:     text.length,
//     charNoSpaces:  text.replace(/\s/g, "").length,
//     sentenceCount: sentences.length,
//     avgWordLength: parseFloat((totalWordLength / words.length).toFixed(1)),
//   };
// }
//
// const passage = "The cosmos is vast and dark. Stars burn for billions of years! " +
//                 "Are we alone? We may never know. But the search continues endlessly.";
//
// const stats = textAnalyzer(passage);
//
// console.log("📊 TEXT ANALYSIS REPORT");
// console.log("─".repeat(35));
// console.log(`Words:            ${stats.wordCount}`);
// console.log(`Characters:       ${stats.charCount}`);
// console.log(`Chars (no spaces):${stats.charNoSpaces}`);
// console.log(`Sentences:        ${stats.sentenceCount}`);
// console.log(`Avg word length:  ${stats.avgWordLength} chars`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Returning an object — functions can return complex data structures, not just primitives
// ✅ /\s+/ regex — matches one or more whitespace characters (handles double spaces)
// ✅ .match() — returns an array of all regex matches in a string (or null if none)
// ✅ .reduce() for sum — the accumulator pattern using array's built-in reduce
//
// 🔗 BUILDS ON: Exercise 31 — functions; Exercise 29 — character analysis loops
// 🚀 NEXT: Exercise 34 — The Palindrome Detector
