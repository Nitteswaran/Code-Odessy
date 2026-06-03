// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 29: The Vowel Counter
// MODULE: Loop Factory | TOPIC: for...of loop, String Characters
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// LinguaLab, a computational linguistics research company, is building a
// phoneme frequency analyzer. Their first tool: a text scanner that counts
// vowels, consonants, and identifies the most frequent vowel in any passage.
// Your tool will be used to analyze everything from Shakespeare to spam emails.
//
// 🎯 YOUR MISSION:
// 1) Use this string: "The quick brown fox jumps over the lazy dog"
// 2) Use a for...of loop to iterate over each character
// 3) Count: total vowels and total consonants (ignore spaces and punctuation)
// 4) Track which individual vowel (a, e, i, o, u) appears most often
// 5) Log a full stats report at the end
//
// 💡 HINT: for...of works on strings directly: for (const char of someString) {...}
//    To track individual vowels, use an object like { a: 0, e: 0, i: 0, o: 0, u: 0 }.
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
// const text = "The quick brown fox jumps over the lazy dog";
//
// const vowelSet = new Set(["a", "e", "i", "o", "u"]);
// const vowelCounts = { a: 0, e: 0, i: 0, o: 0, u: 0 };
// let vowelTotal = 0;
// let consonantTotal = 0;
//
// // for...of loops elegantly over each character in the string
// for (const char of text.toLowerCase()) {
//   if (vowelSet.has(char)) {
//     // It's a vowel — count it overall and individually
//     vowelTotal++;
//     vowelCounts[char]++;
//   } else if (char >= "a" && char <= "z") {
//     // It's a letter but not a vowel → consonant (ignores spaces/punctuation)
//     consonantTotal++;
//   }
//   // Spaces and punctuation: just skip (no else clause needed)
// }
//
// // Find the most frequent vowel
// const mostFreqVowel = Object.entries(vowelCounts)
//   .reduce((best, [vowel, count]) => count > best[1] ? [vowel, count] : best, ["", 0]);
//
// console.log(`📊 TEXT ANALYSIS REPORT`);
// console.log(`─`.repeat(35));
// console.log(`Text:        "${text}"`);
// console.log(`Total chars: ${text.length}`);
// console.log(`Vowels:      ${vowelTotal}`);
// console.log(`Consonants:  ${consonantTotal}`);
// console.log(`\nVowel breakdown:`);
// for (const [v, count] of Object.entries(vowelCounts)) {
//   console.log(`  ${v}: ${"█".repeat(count)} (${count})`);
// }
// console.log(`\nMost frequent vowel: "${mostFreqVowel[0]}" (appears ${mostFreqVowel[1]} times)`);
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ for...of loop — cleanly iterates over each character/item without index management
// ✅ Set.has() — O(1) membership test (faster than array .includes() for large sets)
// ✅ char >= "a" && char <= "z" — comparing characters works alphabetically in JS
// ✅ Object.entries() — converts an object to an array of [key, value] pairs for iteration
//
// 🔗 BUILDS ON: Exercise 21-28 — all loop types
// 🚀 NEXT: Exercise 30 — The Sum Machine
