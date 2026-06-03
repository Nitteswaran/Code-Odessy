// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 54: The Destructured Mission
// MODULE: Object City | TOPIC: Destructuring, Aliases, Defaults, Nested
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Field agents receive mission briefings as deeply nested objects —
// target location, assigned equipment, deadline, priority level.
// Destructuring lets you extract exactly what you need in one
// elegant line, renaming awkward keys, setting defaults for fields
// that might be absent, and even unpacking nested objects and arrays
// all in one declaration.
//
// 🎯 YOUR MISSION:
// 1) Build a missionBriefing object with codename, nested agent
//    {name, rank}, nested target {name, location}, equipment array,
//    deadline, and optionally priority
// 2) Destructure: rename codename → missionName, set priority default="NORMAL"
// 3) Nested destructure agent's name and rank in the same line
// 4) Array destructure: first item as weapon, second as vehicle,
//    rest as remainingGear using the rest (...) operator
// 5) Log all extracted values cleanly
//
// 💡 HINT: Rename with a colon — {codename: missionName} extracts
//    codename but stores it as missionName. Defaults use = inside {}.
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

const missionBriefing = {
  codename: "OPERATION NIGHTFALL",
  agent: {
    name: "Zara Vex",
    rank: "Shadow Agent, Class III",
  },
  target: {
    name:     "Lord Malachar",
    location: "The Black Citadel, Northern Wastes",
  },
  equipment: ["Shadow Dagger", "Grappling Hook", "Smoke Bomb", "Decoder Ring"],
  deadline:  "2026-06-15T03:00:00Z",
  // note: `priority` is intentionally missing to demo the default value
};

// ─── Single destructure statement — all extraction at once ─────────────
const {
  codename: missionName,             // rename: codename → missionName
  priority = "NORMAL",               // default: if undefined, use "NORMAL"
  agent:   { name: agentName, rank },// nested: agent.name → agentName, agent.rank → rank
  target:  { name: targetName, location },  // nested: target.name → targetName
  equipment: [weapon, vehicle, ...remainingGear], // array: first two named, rest collected
  deadline,                          // simple extraction (no rename needed)
} = missionBriefing;

// ─── Log the extracted values ──────────────────────────────────────────
console.log("╔══════════════════════════════════════════╗");
console.log("║          MISSION BRIEFING DECODED        ║");
console.log("╠══════════════════════════════════════════╣");
console.log(`║  Mission:    ${missionName}`);
console.log(`║  Priority:   ${priority}`);         // "NORMAL" — the default
console.log(`║  Agent:      ${agentName}`);
console.log(`║  Rank:       ${rank}`);
console.log(`║  Target:     ${targetName}`);
console.log(`║  Location:   ${location}`);
console.log(`║  Primary:    ${weapon}`);           // "Shadow Dagger"
console.log(`║  Transport:  ${vehicle}`);          // "Grappling Hook"
console.log(`║  Other gear: [${remainingGear}]`);  // ["Smoke Bomb","Decoder Ring"]
console.log(`║  Deadline:   ${deadline}`);
console.log("╚══════════════════════════════════════════╝");

// ─── Destructuring in function parameters ──────────────────────────────
// You can destructure directly in the parameter list too:
function briefAgent({ codename: name, agent: { rank: agentRank }, priority = "NORMAL" }) {
  console.log(`\nBriefing ${agentRank}: your mission is "${name}" (Priority: ${priority})`);
}
briefAgent(missionBriefing);

// ─── Destructuring in a loop ───────────────────────────────────────────
const roster = [
  { id: 1, name: "Zara",  role: "Infiltrator" },
  { id: 2, name: "Kael",  role: "Demolitions" },
  { id: 3, name: "Lyria", role: "Hacker"       },
];
console.log("\nField Team:");
for (const { id, name, role } of roster) {
  console.log(`  [${id}] ${name} — ${role}`);
}

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Destructuring syntax {} — const {a, b} = obj extracts a and b in one line;
//    far cleaner than const a = obj.a; const b = obj.b;
// ✅ Renaming with : and defaults with = — {codename: missionName} renames;
//    {priority = "NORMAL"} provides a fallback when the key is absent
// ✅ Nested destructuring and array rest — you can go as deep as needed;
//    [...rest] collects remaining array elements into a new array
//
// 🔗 BUILDS ON: Exercise 53 — Inventory System (dynamic object access)
// 🚀 NEXT: Exercise 55 — The Deep Clone (shallow vs deep copy, structuredClone)
