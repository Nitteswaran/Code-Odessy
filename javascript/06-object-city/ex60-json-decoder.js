// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 60: The JSON Decoder
// MODULE: Object City | TOPIC: JSON.parse(), JSON.stringify(), try/catch
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Your app talks to an external API that sends raw JSON strings across
// the wire. Sometimes the JSON is perfectly formed; sometimes a network
// glitch corrupts it and JSON.parse() throws. You need a robust pipeline:
// parse safely, extract and enrich the data, then serialize it back to
// pretty JSON for the downstream logging service.
//
// 🎯 YOUR MISSION:
// 1) Define a raw JSON string with nested user data (write it as a string)
// 2) Parse it with JSON.parse() wrapped in try/catch to handle errors
// 3) Extract 4 specific fields from the parsed object
// 4) Add 2 computed fields: fullName (first + last) and accountAge (days)
// 5) JSON.stringify(data, null, 2) for pretty-printed output
// 6) Test with an intentionally broken JSON string to show error handling
//
// 💡 HINT: JSON.stringify(obj, null, 2) — the null is the replacer
//    (unused here), and 2 is the indent width in spaces for pretty output.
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

// ─── Raw JSON string (as received from external API) ───────────────────
// Note: JSON requires double quotes, and the whole thing is a JS string
const rawJsonString = `{
  "id": 4821,
  "firstName": "Zara",
  "lastName": "Vex",
  "email": "zara@realms.io",
  "role": "admin",
  "createdAt": "2023-11-15",
  "preferences": {
    "theme": "dark",
    "notifications": true
  },
  "scores": [980, 1240, 875, 1100]
}`;

// ─── Safe parse function: returns parsed data or null on failure ────────
function safeParse(jsonString) {
  try {
    const data = JSON.parse(jsonString);
    console.log("  Parse: SUCCESS");
    return data;
  } catch (error) {
    // JSON.parse throws a SyntaxError with a descriptive message
    console.error(`  Parse: FAILED — ${error.message}`);
    return null;
  }
}

// ─── Pipeline: parse → extract → enrich → re-serialize ─────────────────
console.log("=== Parsing valid JSON ===");
const parsed = safeParse(rawJsonString);

if (parsed) {
  // Extract 4 specific fields
  const { id, email, role, createdAt, firstName, lastName, scores } = parsed;

  // Compute 2 derived fields
  const fullName    = `${firstName} ${lastName}`;

  const createdDate  = new Date(createdAt);
  const today        = new Date("2026-06-03");
  const msPerDay     = 1000 * 60 * 60 * 24;
  const accountAge   = Math.floor((today - createdDate) / msPerDay); // days since creation

  const highScore    = Math.max(...scores);
  const avgScore     = (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(1);

  // Build enriched output object
  const enriched = {
    id,
    fullName,          // computed
    email,
    role,
    accountAge,        // computed
    createdAt,
    highScore,         // bonus computed
    avgScore: Number(avgScore),
    preferences: parsed.preferences,
  };

  // Pretty-print with 2-space indent
  const prettyJson = JSON.stringify(enriched, null, 2);
  console.log("\n=== Enriched & Pretty-Printed JSON ===");
  console.log(prettyJson);
}

// ─── Error handling: intentionally broken JSON ─────────────────────────
console.log("\n=== Parsing broken JSON strings ===");

const brokenExamples = [
  `{ "name": "Kael",  "role": admin }`,          // missing quotes on value
  `{ "name": "Lyria"  "level": 5 }`,             // missing comma
  `{ "name": "Damon", "items": [1, 2, 3 }`,      // unclosed array bracket
];

brokenExamples.forEach((bad, i) => {
  console.log(`\n  Broken example ${i + 1}: ${bad.substring(0, 35)}...`);
  const result = safeParse(bad);
  if (!result) console.log("  → Handled gracefully, no crash.");
});

// ─── Bonus: JSON.stringify with a replacer to hide sensitive fields ─────
if (parsed) {
  const SENSITIVE = ["email"];
  const redacted = JSON.stringify(parsed, (key, value) =>
    SENSITIVE.includes(key) ? "[REDACTED]" : value
  , 2);
  console.log("\n=== Redacted version (email hidden) ===");
  console.log(redacted.split("\n").slice(0, 6).join("\n") + "\n  ...");
}

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ JSON.parse() — converts a JSON string to a live JavaScript object;
//    throws SyntaxError on any malformation — always wrap in try/catch
// ✅ JSON.stringify(obj, null, 2) — converts an object to a JSON string;
//    null = no replacer filter, 2 = indent spaces for human-readable output
// ✅ try/catch for JSON errors — the only safe way to handle untrusted JSON;
//    catch receives a SyntaxError whose .message describes the parse problem
//
// 🔗 BUILDS ON: Exercise 59 — Object to Array (Object static methods)
// 🚀 NEXT: Module 07 — DOM Playground (JavaScript meets the browser)
