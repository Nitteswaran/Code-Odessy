# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 153: The Coordinate Vault
# MODULE: Data Vaults | TOPIC: Lists of Tuples, Sorting, Math
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# A mapping app stores city locations as (x, y, name) tuples.
# You need to find the closest location to any reference point,
# sort the full list by distance, and group sites into proximity
# zones so users see "nearby", "medium", and "far" results.
#
# 🎯 YOUR MISSION:
# 1) 8 locations as (x, y, name) tuples
# 2) distance(p1, p2): Euclidean distance using math.sqrt
# 3) Sort all locations by distance from the origin (0, 0)
# 4) Find the closest location to a given point like (3, 4)
# 5) Group: near (<5 units), medium (5–10), far (>10)
# 6) Print a formatted distance table
#
# 💡 HINT: sorted(locations, key=lambda loc: distance((loc[0], loc[1]), ref))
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
# ────────────────────────────────────────────────────
import math
from collections import namedtuple

# ── 1: 8 locations ───────────────────────────────────
Location = namedtuple("Location", ["x", "y", "name"])

locations = [
    Location(1,  2,  "Coffee Shop"),
    Location(4,  3,  "Library"),
    Location(7,  1,  "Gym"),
    Location(2,  8,  "Park"),
    Location(9,  6,  "Mall"),
    Location(0,  5,  "Hospital"),
    Location(12, 3,  "Airport"),
    Location(5,  11, "Stadium"),
]


# ── 2: Euclidean distance ─────────────────────────────
def distance(p1, p2):
    """Euclidean distance between two (x, y) points or Location namedtuples."""
    x1, y1 = p1[0], p1[1]
    x2, y2 = p2[0], p2[1]
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# ── 3: Sort by distance from origin ──────────────────
ORIGIN = (0, 0)
by_distance = sorted(locations, key=lambda loc: distance(loc, ORIGIN))

print("=== Distance from Origin (0, 0) ===")
print(f"{'Rank':<5} {'Name':<15} {'(x, y)':<12} {'Distance':>9}")
print("-" * 45)
for rank, loc in enumerate(by_distance, 1):
    dist = distance(loc, ORIGIN)
    print(f"{rank:<5} {loc.name:<15} ({loc.x:>2}, {loc.y:>2})   {dist:>8.2f}")


# ── 4: Closest to a given reference point ────────────
def closest_to(ref, loc_list):
    """Return the location nearest to ref (x, y)."""
    return min(loc_list, key=lambda loc: distance(loc, ref))

ref_point = (3, 4)
nearest = closest_to(ref_point, locations)
print(f"\nClosest to {ref_point}: {nearest.name}  "
      f"(distance {distance(nearest, ref_point):.2f})")


# ── 5: Proximity grouping ─────────────────────────────
def group_by_proximity(ref, loc_list, near_threshold=5, far_threshold=10):
    groups = {"near": [], "medium": [], "far": []}
    for loc in loc_list:
        d = distance(loc, ref)
        if d < near_threshold:
            groups["near"].append((loc, d))
        elif d <= far_threshold:
            groups["medium"].append((loc, d))
        else:
            groups["far"].append((loc, d))
    # Sort within each group
    for key in groups:
        groups[key].sort(key=lambda t: t[1])
    return groups

groups = group_by_proximity(ref_point, locations)

print(f"\n=== Proximity Zones from {ref_point} ===")
for zone, members in groups.items():
    label = f"{zone.upper():7s} (<5)" if zone == "near" else \
            f"{zone.upper():7s} (5-10)" if zone == "medium" else \
            f"{zone.upper():7s} (>10)"
    if members:
        names = ", ".join(f"{loc.name} ({d:.1f})" for loc, d in members)
        print(f"  {label}: {names}")
    else:
        print(f"  {label}: (none)")


# ── 6: Full formatted table ───────────────────────────
print("\n=== Full Distance Table (from origin) ===")
print(f"{'Name':<15} {'x':>4} {'y':>4} {'→ origin':>10} {'→ (3,4)':>10}")
print("-" * 50)
for loc in sorted(locations, key=lambda l: l.name):
    d_origin = distance(loc, ORIGIN)
    d_ref    = distance(loc, ref_point)
    print(f"{loc.name:<15} {loc.x:>4} {loc.y:>4} {d_origin:>10.2f} {d_ref:>10.2f}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ namedtuple — lightweight, readable record type; fields accessed by name or index
# ✅ sorted with key — sort any sequence by a computed value without modifying the original
# ✅ Euclidean distance — math.sqrt((dx**2) + (dy**2)) is the straight-line distance
# ✅ grouping pattern — classify items by computed value into labelled buckets
#
# 🔗 BUILDS ON: Exercise 152 — Sets (collections and membership); tuples as immutable records
# 🚀 NEXT: Exercise 154 — The Word Frequency Map
