// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 31: The Calculator Toolbox
// MODULE: Function Workshop | TOPIC: Basic Functions, Parameters, Return Values
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// You're building the core computation engine for CalcPro, a scientific
// calculator app used by engineers and students worldwide. Each mathematical
// operation lives in its own function — reusable, testable, and independent.
// Edge cases must be handled gracefully; a calculator that crashes on division
// by zero is a calculator that gets a one-star review.
//
// 🎯 YOUR MISSION:
// 1) Write four functions: add(a, b), subtract(a, b), multiply(a, b), divide(a, b)
// 2) divide() must return an error message string if b === 0 (don't crash!)
// 3) Write a calculate(operation, a, b) function that accepts an operation
//    name ("add", "subtract", etc.) and calls the right function
// 4) Test all operations, including dividing by zero
//
// 💡 HINT: Look up "JavaScript function declaration vs function expression" —
//    there are multiple ways to write functions. Also try "JavaScript return statement".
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
// // Four core operation functions — each takes two numbers and returns a result
// function add(a, b)      { return a + b; }
// function subtract(a, b) { return a - b; }
// function multiply(a, b) { return a * b; }
//
// function divide(a, b) {
//   if (b === 0) {
//     return "Error: Cannot divide by zero"; // Return error, don't throw
//   }
//   return a / b;
// }
//
// // Dispatcher function: routes to the right operation by name
// function calculate(operation, a, b) {
//   switch (operation) {
//     case "add":      return add(a, b);
//     case "subtract": return subtract(a, b);
//     case "multiply": return multiply(a, b);
//     case "divide":   return divide(a, b);
//     default:         return `Error: Unknown operation "${operation}"`;
//   }
// }
//
// // Test all operations
// console.log("🧮 CALCULATOR TOOLBOX");
// console.log("─".repeat(35));
// console.log(`10 + 5  = ${calculate("add",      10, 5)}`);
// console.log(`10 - 5  = ${calculate("subtract", 10, 5)}`);
// console.log(`10 × 5  = ${calculate("multiply", 10, 5)}`);
// console.log(`10 ÷ 5  = ${calculate("divide",   10, 5)}`);
// console.log(`10 ÷ 0  = ${calculate("divide",   10, 0)}`); // Edge case
// console.log(`10 ^ ?? = ${calculate("power",    10, 2)}`); // Unknown op
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Function declaration — function name(params) { return value; } — hoisted to top of scope
// ✅ return statement — exits the function and sends a value back to the caller
// ✅ Parameters vs arguments — parameters are the names in definition, arguments are the values passed in
// ✅ Guard clause — checking for bad input at the top of a function and returning early
//
// 🔗 BUILDS ON: Starting fresh in Module 04!
// 🚀 NEXT: Exercise 32 — The Temperature Converter
