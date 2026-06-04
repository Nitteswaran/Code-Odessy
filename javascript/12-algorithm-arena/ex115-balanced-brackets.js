// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 115: The Balanced Brackets
// MODULE: Algorithm Arena | TOPIC: Stack Data Structure
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your code linter needs to validate bracket matching before compilation.
// Every opening bracket — (, [, { — must be closed by its matching partner
// in the correct order. A stack is the perfect data structure: push when
// you see an opener, pop and verify when you see a closer.
// The string is valid only if the stack is empty at the very end.
//
// 🎯 YOUR MISSION:
// 1) Use an array as a stack with push() and pop()
// 2) Opening brackets ( [ { → push onto the stack
// 3) Closing bracket ) ] } → pop the top of the stack; if it doesn't match,
//    the string is invalid
// 4) At the end: valid only if the stack is empty
// 5) Return { valid: boolean, message: string }
// 6) Test: "([]{})"→valid, "([)]"→invalid, "{[}"→invalid, "((("→invalid, ""→valid
//
// 💡 HINT: Build a closing→opening map:
//    const pairs = { ')': '(', ']': '[', '}': '{' }
//    Then check: stack.pop() === pairs[char]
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
// ────────────────────────────────────────────────────

// Map each closing bracket to its expected opening bracket
const PAIRS = { ')': '(', ']': '[', '}': '{' };
const OPENERS = new Set(['(', '[', '{']);
const CLOSERS = new Set([')', ']', '}']);

function checkBrackets(str) {
  const stack = [];

  for (let i = 0; i < str.length; i++) {
    const ch = str[i];

    if (OPENERS.has(ch)) {
      stack.push(ch);                        // push any opening bracket

    } else if (CLOSERS.has(ch)) {
      if (stack.length === 0) {
        // No opener on the stack — unexpected closing bracket
        return {
          valid: false,
          message: `Invalid: unexpected '${ch}' at position ${i} (nothing to close)`,
        };
      }

      const top = stack.pop();
      if (top !== PAIRS[ch]) {
        // The opener we popped doesn't match this closer
        return {
          valid: false,
          message: `Invalid: '${ch}' at position ${i} closes '${top}', not '${PAIRS[ch]}'`,
        };
      }
    }
    // Non-bracket characters are simply ignored
  }

  if (stack.length > 0) {
    return {
      valid: false,
      message: `Invalid: ${stack.length} unclosed bracket(s) remaining: ${stack.join(' ')}`,
    };
  }

  return { valid: true, message: 'Valid: all brackets are matched and correctly ordered' };
}

// --- Test suite ---
const tests = [
  { input: '([]{})',    expectedValid: true  },
  { input: '([)]',      expectedValid: false },
  { input: '{[}',       expectedValid: false },
  { input: '(((',        expectedValid: false },
  { input: '',          expectedValid: true  },
  { input: '{}[]()<>', expectedValid: true  },   // <> are not brackets, so they're ignored
  { input: '({[]})',   expectedValid: true  },
  { input: ']',         expectedValid: false },
];

console.log('Bracket Validation Results:\n');
for (const { input, expectedValid } of tests) {
  const result = checkBrackets(input);
  const pass = result.valid === expectedValid;
  const icon = pass ? '✅' : '❌';
  const label = `"${input || '(empty)'}"`.padEnd(14);
  console.log(`  ${icon} ${label} → ${result.message}`);
}

// --- Stack walkthrough for a valid example ---
console.log('\n── Stack trace for "([]{})" ──\n');
const trace = '([]{})';
const traceStack = [];
for (const ch of trace) {
  if (OPENERS.has(ch)) {
    traceStack.push(ch);
    console.log(`  Push '${ch}'  → stack: [${traceStack.join(', ')}]`);
  } else if (CLOSERS.has(ch)) {
    const popped = traceStack.pop();
    const match = popped === PAIRS[ch] ? '✅ match' : '❌ mismatch';
    console.log(`  Pop  '${popped}' for '${ch}' → ${match}  stack: [${traceStack.join(', ')}]`);
  }
}
console.log(`  Stack empty? ${traceStack.length === 0 ? '✅ Yes — valid!' : '❌ No — invalid!'}`);

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Stack (LIFO) — Last In, First Out; push adds to top, pop removes from top
// ✅ Bracket matching algorithm — open→push, close→pop-and-verify, end→stack empty
// ✅ Why order matters — "([)]" has the right characters but wrong nesting
// ✅ Hash map for pair lookup — O(1) lookup beats a chain of if/else comparisons
//
// 🔗 BUILDS ON: Exercise 114 — Roman Numerals (lookup maps)
// 🚀 NEXT: Exercise 116 — Two Sum
