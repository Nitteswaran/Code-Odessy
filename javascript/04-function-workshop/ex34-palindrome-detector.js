// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 34: The Palindrome Detector
// MODULE: Function Workshop | TOPIC: Functions, String Manipulation, Boolean Return
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// WordSmith is a word puzzle game where players score massive bonus points for
// spotting hidden palindromes — words or phrases that read the same forwards and
// backwards. The tricky part: spaces and punctuation don't count, and
// capitalization is ignored. "A man, a plan, a canal: Panama!" is a valid
// palindrome. Your detector needs to be sharp enough to catch them all.
//
// 🎯 YOUR MISSION:
// 1) Write a function isPalindrome(str) that returns true or false
// 2) Step 1: Normalize — lowercase the string, remove all non-alphanumeric chars
// 3) Step 2: Compare the cleaned string to its reverse
// 4) Test ALL of these:
//    - "racecar" → true
//    - "A man a plan a canal Panama" → true
//    - "hello" → false
//    - "Was it a car or a cat I saw" → true
//    - "No lemon no melon" → true
//
// 💡 HINT: To remove non-alphanumeric chars, look up "JavaScript replace regex /[^a-z0-9]/g".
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
// function isPalindrome(str) {
//   // Step 1: Normalize — lowercase + keep only alphanumeric characters
//   // /[^a-z0-9]/g matches anything that is NOT a letter or digit
//   // The g flag means "replace ALL occurrences, not just the first"
//   const cleaned = str.toLowerCase().replace(/[^a-z0-9]/g, "");
//
//   // Step 2: Reverse the cleaned string using the classic split/reverse/join
//   const reversed = cleaned.split("").reverse().join("");
//
//   // Step 3: Compare — returns a boolean directly
//   return cleaned === reversed;
// }
//
// // Test suite
// const tests = [
//   { input: "racecar",                            expected: true  },
//   { input: "A man a plan a canal Panama",        expected: true  },
//   { input: "hello",                              expected: false },
//   { input: "Was it a car or a cat I saw",        expected: true  },
//   { input: "No lemon no melon",                  expected: true  },
//   { input: "JavaScript",                         expected: false },
//   { input: "Never odd or even",                  expected: true  },
// ];
//
// console.log("🔍 PALINDROME DETECTOR");
// console.log("─".repeat(50));
// tests.forEach(({ input, expected }) => {
//   const result = isPalindrome(input);
//   const status = result === expected ? "✅" : "❌ WRONG";
//   console.log(`${status} "${input}" → ${result}`);
// });
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Regex character class [^...] — the ^ inside [] means "NOT these characters"
// ✅ Returning a boolean — functions can return the result of a comparison directly
// ✅ Normalization step — cleaning input before comparing avoids false negatives
// ✅ Test suite pattern — testing multiple cases with an array of {input, expected} objects
//
// 🔗 BUILDS ON: Exercise 02 — string reversal pattern
// 🚀 NEXT: Exercise 35 — The Grade Calculator
