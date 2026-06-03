# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 140: The Break Escape
# MODULE: Control Tower | TOPIC: break, continue, else on loops
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're navigating a dungeon one room at a time. Each room has a type:
# traps must be avoided (continue), treasure can be collected, and the
# exit ends your journey (break). If you clear all rooms without finding
# the exit, the loop's else clause fires — and you're trapped forever.
#
# 🎯 YOUR MISSION:
# 1) Create a list of 15 rooms with types: "normal", "trap", "exit", "treasure"
# 2) Use a for loop through all rooms
# 3) continue on "trap" rooms (skip, take damage)
# 4) break on "exit" (escape!)
# 5) Collect treasure items in a list
# 6) Use the loop's else clause for "no exit found" scenario
# 7) Print a full journey report
#
# 💡 HINT: for x in items: ... else: ... — the else block runs ONLY if
#    the loop finished without hitting a break statement.
#    Real engineers look things up — that's not cheating.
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
rooms = [
    {"id": 1,  "type": "normal",   "desc": "A dusty corridor"},
    {"id": 2,  "type": "treasure", "desc": "A gleaming gold coin"},
    {"id": 3,  "type": "trap",     "desc": "A spike pit — leap back!"},
    {"id": 4,  "type": "normal",   "desc": "An empty chamber"},
    {"id": 5,  "type": "treasure", "desc": "An ancient sword"},
    {"id": 6,  "type": "trap",     "desc": "Poisoned darts — duck!"},
    {"id": 7,  "type": "normal",   "desc": "A torch-lit hallway"},
    {"id": 8,  "type": "treasure", "desc": "A healing potion"},
    {"id": 9,  "type": "normal",   "desc": "A carved stone door"},
    {"id": 10, "type": "trap",     "desc": "A rolling boulder!"},
    {"id": 11, "type": "normal",   "desc": "A mossy alcove"},
    {"id": 12, "type": "treasure", "desc": "A magic scroll"},
    {"id": 13, "type": "normal",   "desc": "The smell of fresh air"},
    {"id": 14, "type": "exit",     "desc": "A door of golden light!"},
    {"id": 15, "type": "normal",   "desc": "You never reach this room"},
]

treasure_bag  = []
rooms_visited = []
traps_hit     = 0

print("=" * 52)
print("   ⚔️   DUNGEON ESCAPE — Room-by-Room Journal")
print("=" * 52)

for room in rooms:
    room_id   = room["id"]
    room_type = room["type"]
    desc      = room["desc"]

    print(f"\n  [Room {room_id:>2}] {desc}")

    if room_type == "trap":
        traps_hit += 1
        print(f"         🪤 TRAP! You dodge and continue...")
        continue                        # ← skip the rest, go to next room

    rooms_visited.append(room_id)

    if room_type == "treasure":
        treasure_bag.append(desc)
        print(f"         💎 TREASURE collected!")

    elif room_type == "exit":
        print(f"         🚪 EXIT FOUND — you escape the dungeon!")
        break                           # ← leave the loop immediately

    elif room_type == "normal":
        print(f"         👣 Nothing here. Moving on.")

else:
    # This runs ONLY if the loop ended without a break (no exit found)
    print("\n  ☠️  You searched every room... but there is no exit.")
    print("  The dungeon has claimed another soul.")

# Journey report
print()
print("=" * 52)
print("  📋  JOURNEY REPORT")
print("=" * 52)
print(f"  Rooms entered (excl. traps) : {len(rooms_visited)}")
print(f"  Traps dodged                : {traps_hit}")
print(f"  Treasure collected          : {len(treasure_bag)}")
for item in treasure_bag:
    print(f"    • {item}")
print("=" * 52)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ break — immediately exits the loop; remaining iterations are skipped
# ✅ continue — skips to the NEXT iteration; code below continue is skipped
# ✅ for/else — the else block runs only when the loop exits NORMALLY (no break)
# ✅ Collecting items — append() during a loop builds a list of matching items
#
# 🔗 BUILDS ON: Exercise 139 — enumerate() and zip()
# 🚀 NEXT: Exercise 141 — The Greeting Factory (Module 03!)
