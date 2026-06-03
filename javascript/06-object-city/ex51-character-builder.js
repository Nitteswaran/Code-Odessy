// ═══════════════════════════════════════════════════════
// 🎯 EXERCISE 51: The Character Builder
// MODULE: Object City | TOPIC: Objects, Methods, `this`
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A brand-new RPG engine needs its character system built from scratch.
// Characters aren't just data — they have BEHAVIOR. They level up,
// absorb damage, loot items, and can print their own status cards.
// All of that lives on one object, and `this` is how each method
// refers back to its own character's data.
//
// 🎯 YOUR MISSION:
// 1) Create a character object: name="Zara", class="Rogue", level=1,
//    hp=80, maxHp=80, attack=15, inventory=[]
// 2) Method levelUp(): level++, maxHp+=20, hp=maxHp, attack+=5
// 3) Method takeDamage(amount): hp-=amount, log result, handle death
// 4) Method addItem(item): push item into inventory, log confirmation
// 5) Method statusCard(): print a formatted stat block
// 6) Run a combat simulation: level up, add items, take damage, print card
//
// 💡 HINT: Inside a method, `this` refers to the object the method
//    belongs to. `this.hp` reads/writes the object's own hp property.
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

const zara = {
  name:      "Zara",
  class:     "Rogue",
  level:     1,
  hp:        80,
  maxHp:     80,
  attack:    15,
  inventory: [],

  // levelUp: grow all stats and restore HP to new maximum
  levelUp() {
    this.level  += 1;
    this.maxHp  += 20;
    this.hp      = this.maxHp;   // full heal on level up
    this.attack += 5;
    console.log(`⬆️  ${this.name} reached Level ${this.level}! MaxHP: ${this.maxHp}, Attack: ${this.attack}`);
  },

  // takeDamage: reduce HP, announce result, detect death
  takeDamage(amount) {
    this.hp -= amount;
    if (this.hp <= 0) {
      this.hp = 0;
      console.log(`💀 ${this.name} took ${amount} damage and has fallen! (0/${this.maxHp} HP)`);
    } else {
      console.log(`🩸 ${this.name} took ${amount} damage. HP: ${this.hp}/${this.maxHp}`);
    }
  },

  // addItem: append to inventory array
  addItem(item) {
    this.inventory.push(item);
    console.log(`🎒 ${this.name} picked up "${item}". Inventory: [${this.inventory.join(", ")}]`);
  },

  // statusCard: formatted stat block
  statusCard() {
    const hpBar = "█".repeat(Math.round(this.hp / this.maxHp * 10))
                + "░".repeat(10 - Math.round(this.hp / this.maxHp * 10));
    console.log("┌─────────────────────────────────┐");
    console.log(`│  ${this.name.padEnd(10)} — ${this.class.padEnd(10)}  LVL ${this.level}  │`);
    console.log("├─────────────────────────────────┤");
    console.log(`│  HP:     [${hpBar}] ${this.hp}/${this.maxHp}`.padEnd(35) + "│");
    console.log(`│  Attack: ${this.attack}`.padEnd(35) + "│");
    console.log(`│  Items:  ${this.inventory.length > 0 ? this.inventory.join(", ") : "none"}`.padEnd(35) + "│");
    console.log("└─────────────────────────────────┘");
  },
};

// ─── Combat Simulation ─────────────────────────────────────────────────
console.log("=== START ===");
zara.statusCard();

zara.levelUp();
zara.addItem("Shadow Dagger");
zara.addItem("Smoke Bomb");

zara.takeDamage(30);
zara.takeDamage(45);

console.log("\n=== CURRENT STATUS ===");
zara.statusCard();

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Object methods — functions defined as properties of an object;
//    called with dot notation: zara.levelUp()
// ✅ `this` keyword — inside a method, `this` refers to the object
//    the method was called on, giving access to all its other properties
// ✅ Mutating own properties — this.hp -= amount modifies the object's
//    state in place; methods can both read AND write their object's data
//
// 🔗 BUILDS ON: Exercise 50 — Chunk Splitter (algorithm + complex return objects)
// 🚀 NEXT: Exercise 52 — The Profile Merger (spread operator, immutability)
