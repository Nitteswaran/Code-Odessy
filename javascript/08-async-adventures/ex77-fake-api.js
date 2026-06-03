// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 77: The Fake API
// MODULE: Async Adventures | TOPIC: Mock APIs + Async CRUD
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Before a real backend exists, smart frontend developers build
// mock APIs. This lets the UI team work independently, test edge
// cases, and simulate real network behavior — including errors
// and delays — all from a simple in-memory data store.
//
// 🎯 YOUR MISSION:
// 1) Create an in-memory "database" (plain object keyed by ID)
// 2) Async getUser(id) — 100-300ms delay, rejects if user not found
// 3) Async createUser(data) — generates an ID, adds to DB, returns new user
// 4) Async updateUser(id, data) — merges data, rejects if not found
// 5) Async deleteUser(id) — removes from DB, rejects if not found
// 6) Test the full CRUD cycle in sequence
//
// 💡 HINT: A random delay: Math.floor(Math.random() * 200) + 100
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

// ── The "Database" ─────────────────────────────────────
const db = {
  users: {
    1: { id: 1, name: "Alice Chen",   email: "alice@dev.io",   role: "admin" },
    2: { id: 2, name: "Bob Martinez", email: "bob@dev.io",     role: "user" },
    3: { id: 3, name: "Carol Singh",  email: "carol@dev.io",   role: "user" },
  },
  nextId: 4
};

// Helper: random network delay 100-300ms
const networkDelay = () => new Promise(resolve =>
  setTimeout(resolve, Math.floor(Math.random() * 200) + 100)
);

// ── CRUD Operations ────────────────────────────────────

async function getUser(id) {
  await networkDelay();
  const user = db.users[id];
  if (!user) throw new Error(`User ${id} not found`);
  return { ...user }; // return a copy, not the reference
}

async function getAllUsers() {
  await networkDelay();
  return Object.values(db.users).map(u => ({ ...u }));
}

async function createUser(data) {
  await networkDelay();
  if (!data.name || !data.email) {
    throw new Error("Validation error: name and email are required");
  }
  const id = db.nextId++;
  const newUser = { id, role: "user", ...data };
  db.users[id] = newUser;
  return { ...newUser };
}

async function updateUser(id, updates) {
  await networkDelay();
  if (!db.users[id]) throw new Error(`User ${id} not found`);
  db.users[id] = { ...db.users[id], ...updates };
  return { ...db.users[id] };
}

async function deleteUser(id) {
  await networkDelay();
  if (!db.users[id]) throw new Error(`User ${id} not found`);
  const deleted = { ...db.users[id] };
  delete db.users[id];
  return { deleted: true, user: deleted };
}

// ── CRUD Test Cycle ────────────────────────────────────
async function testCRUD() {
  console.log("🗃️  FAKE API — Full CRUD Test\n");

  // READ: Get all existing users
  console.log("📖 GET all users:");
  const all = await getAllUsers();
  all.forEach(u => console.log(`   [${u.id}] ${u.name} (${u.role})`));

  // READ: Get single user
  console.log("\n📖 GET user 2:");
  const user2 = await getUser(2);
  console.log(`   Found: ${user2.name} — ${user2.email}`);

  // CREATE: Add a new user
  console.log("\n📝 CREATE new user:");
  const newUser = await createUser({ name: "Diana Fox", email: "diana@dev.io", role: "moderator" });
  console.log(`   Created: [${newUser.id}] ${newUser.name}`);

  // UPDATE: Change a field
  console.log("\n✏️  UPDATE user 1 (promote to super-admin):");
  const updated = await updateUser(1, { role: "super-admin", lastSeen: "2026-06-03" });
  console.log(`   Updated: ${updated.name} is now ${updated.role}`);

  // DELETE: Remove a user
  console.log("\n🗑️  DELETE user 3:");
  const result = await deleteUser(3);
  console.log(`   Deleted: ${result.user.name}`);

  // FINAL STATE
  console.log("\n📖 Final DB state:");
  const final = await getAllUsers();
  final.forEach(u => console.log(`   [${u.id}] ${u.name} (${u.role})`));

  // ERROR: Try to get deleted user
  console.log("\n❌ GET user 3 (deleted):");
  try {
    await getUser(3);
  } catch (err) {
    console.log(`   Error caught: ${err.message}`);
  }
}

testCRUD();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ In-memory mock DB — a plain object is all you need for a realistic fake backend
// ✅ Async CRUD pattern — each operation is an async function with simulated delay
// ✅ Return copies — spread operator {...user} prevents external mutation of DB records
//
// 🔗 BUILDS ON: Exercise 72 — sequential async chains
// 🚀 NEXT: Exercise 78 — The Error Handler
