# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 139: The List Walker
# MODULE: Control Tower | TOPIC: for loop, enumerate(), zip()
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# The city marathon is over and 5 exhausted runners are waiting for
# their official results. Your timing system has two separate lists —
# one with names, one with finish times. Using enumerate() and zip(),
# you'll elegantly merge them, sort by time, and display the podium.
#
# 🎯 YOUR MISSION:
# 1) Define runners and times lists
# 2) Use enumerate() to add position numbers to the original list
# 3) Use zip() to pair names with times
# 4) Sort the combined data by time (ascending)
# 5) Display podium with medals 🥇🥈🥉 for top 3
#
# 💡 HINT: zip(runners, times) pairs each name with its time.
#    sorted(pairs, key=lambda x: x[1]) sorts by the second element.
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
runners = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
times   = [12.3, 11.8, 13.1, 11.5, 12.9]   # minutes

medals  = ["🥇", "🥈", "🥉"]

print("=" * 50)
print("     🏃  CITY MARATHON — OFFICIAL RESULTS")
print("=" * 50)

# Step 1: Show original registration order with enumerate()
print("\n  ── Registration Order ─────────────────────")
print(f"  {'No.':<5} {'Runner':<12} {'Time (min)':>10}")
print("  " + "─" * 30)
for idx, (name, time) in enumerate(zip(runners, times), start=1):
    print(f"  {idx:<5} {name:<12} {time:>10.1f}")

# Step 2: Sort by time
ranked = sorted(zip(runners, times), key=lambda pair: pair[1])

print("\n  ── Final Standings (sorted by time) ────────")
print(f"  {'Rank':<6} {'Runner':<12} {'Time (min)':>10}  {'Medal'}")
print("  " + "─" * 38)
for rank, (name, time) in enumerate(ranked, start=1):
    medal = medals[rank - 1] if rank <= 3 else "  "
    print(f"  {rank:<6} {name:<12} {time:>10.1f}  {medal}")

# Step 3: Podium announcement
winner_name, winner_time = ranked[0]
print()
print("  🏁  PODIUM ANNOUNCEMENT:")
for rank, (name, time) in enumerate(ranked[:3], start=1):
    medal = medals[rank - 1]
    diff  = time - winner_time
    diff_str = "(+{:.1f} min)".format(diff) if diff > 0 else "(winner)"
    print(f"  {medal}  Place {rank}: {name:<12} {time:.1f} min  {diff_str}")

print()
print(f"  Fastest time : {winner_time} min by {winner_name}")
avg_time = sum(times) / len(times)
print(f"  Average time : {avg_time:.2f} min")
print("=" * 50)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ enumerate() — adds an automatic counter to any iterable: (index, value)
# ✅ zip() — combines two lists into pairs: (name, time) tuples
# ✅ sorted() with key= — sort any iterable by a custom rule (e.g. by 2nd element)
# ✅ lambda in sorted — a one-line anonymous function used as a sort key
#
# 🔗 BUILDS ON: Exercise 138 — nested loops and patterns
# 🚀 NEXT: Exercise 140 — The Break Escape
