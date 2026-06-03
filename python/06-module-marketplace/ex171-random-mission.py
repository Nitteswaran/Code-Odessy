# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 171: The Random Mission
# MODULE: Module Marketplace | TOPIC: random module (choice, shuffle, randint, sample, seed)
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're the lead developer for "Dungeon Quest" — a board game that needs
# a randomization engine for everything: dice rolls, shuffled card decks,
# random loot drops, and a "weighted" rarity system where legendary items
# are rare and common items appear all the time. Fair dice, unfair loot.
#
# 🎯 YOUR MISSION:
# 1) random.randint() for a standard 6-sided and a 20-sided dice roll
# 2) random.shuffle() to shuffle a 52-card deck
# 3) random.choice() for a random loot drop from the treasure chest
# 4) random.sample() to pick 5 random players from a pool of 20
# 5) random.choices(weights=[...]) for weighted rarity (rare items less likely)
# 6) random.seed() for reproducible "same game" mode
#
# 💡 HINT: random.choices() (with an 's') allows weights and repetition; random.sample() doesn't repeat.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
#
# ────────────────────────────────────────────────────
import random

print("═" * 55)
print("  🎲  DUNGEON QUEST — Randomization Engine")
print("═" * 55)

# ── STEP 1: Dice rolls ─────────────────────────────────────────────────────────
d6  = random.randint(1, 6)    # 6-sided dice: 1 to 6 inclusive
d20 = random.randint(1, 20)   # 20-sided dice: D&D style

print(f"\n🎲  DICE ROLLS:")
print(f"  D6  roll  → {d6}  {'💀 Critical fail!' if d6 == 1 else '⚔️  Hit!' if d6 >= 4 else 'Miss...'}")
print(f"  D20 roll  → {d20}  {'🌟 Nat 20! CRITICAL!' if d20 == 20 else '✅ Success!' if d20 >= 10 else '❌ Failure...'}")

# ── STEP 2: Shuffle a card deck ───────────────────────────────────────────────
suits  = ["♠", "♥", "♦", "♣"]
values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
deck   = [f"{v}{s}" for s in suits for v in values]   # 52 cards

print(f"\n🃏  CARD DECK ({len(deck)} cards):")
print(f"  Before shuffle: {deck[:6]} ...")
random.shuffle(deck)   # In-place shuffle — modifies the list directly
print(f"  After shuffle:  {deck[:6]} ...")
print(f"  Top 5 cards dealt: {deck[:5]}")

# ── STEP 3: Random loot drop ──────────────────────────────────────────────────
loot_table = [
    "Gold Coin", "Iron Sword", "Wooden Shield",
    "Healing Potion", "Magic Scroll", "Rusty Dagger",
    "Silver Ring", "Dragon Scale", "Ancient Map"
]

drop = random.choice(loot_table)   # Pick one item at random (equal probability)
print(f"\n🧰  LOOT DROP:")
print(f"  You found: {drop}!")

# ── STEP 4: Pick 5 random players from 20 ────────────────────────────────────
all_players = [f"Player_{i:02d}" for i in range(1, 21)]   # Player_01 … Player_20
chosen      = random.sample(all_players, 5)   # 5 unique players, no repeats!

print(f"\n👥  PLAYER SELECTION (5 from {len(all_players)}):")
print(f"  Selected: {', '.join(chosen)}")
print(f"  Note: random.sample() never picks the same player twice")

# ── STEP 5: Weighted rarity system ────────────────────────────────────────────
items   = ["Common Pebble", "Uncommon Gem", "Rare Crystal", "Epic Artifact", "Legendary Excalibur"]
weights = [60, 25, 10, 4, 1]   # Out of 100 — Legendary has 1% chance!

print(f"\n⚔️   WEIGHTED LOOT DROPS (100 trials):")
drops = random.choices(items, weights=weights, k=100)   # k=100 picks WITH repetition

from collections import Counter
drop_counts = Counter(drops)
for item in items:
    count = drop_counts.get(item, 0)
    bar   = "█" * count
    print(f"  {item:<25} {bar:<60} {count:>3}/100")

# Single weighted pull
single_drop = random.choices(items, weights=weights, k=1)[0]
print(f"\n  🎁 Single pull result: {single_drop}")

# ── STEP 6: Seed for reproducible games ───────────────────────────────────────
print(f"\n🌱  SEEDED GAME MODE:")
random.seed(42)   # Same seed = same sequence every time
seed_rolls = [random.randint(1, 6) for _ in range(5)]
print(f"  Seed 42, rolls: {seed_rolls}")

random.seed(42)   # Reset to same seed
seed_rolls2 = [random.randint(1, 6) for _ in range(5)]
print(f"  Seed 42 again:  {seed_rolls2}  ← Identical! Great for replays.")

random.seed(99)
seed_rolls3 = [random.randint(1, 6) for _ in range(5)]
print(f"  Seed 99 rolls:  {seed_rolls3}  ← Different seed, different rolls")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ random.randint(a, b) — inclusive on both ends (unlike Python range!)
# ✅ random.shuffle() — in-place; returns None, modifies original list
# ✅ random.choice() vs random.choices() — singular picks one; plural picks k with weights
# ✅ random.sample() — picks k unique items (no replacement); great for tournaments
# ✅ random.seed() — deterministic random for testing, replays, and reproducible results

# 🔗 BUILDS ON: Starting fresh! (Module Marketplace begins)
# 🚀 NEXT: Exercise 172 — The Date Stamper
