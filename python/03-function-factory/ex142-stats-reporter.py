# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 142: The Stats Reporter
# MODULE: Function Factory | TOPIC: Functions, Lists, math module
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're writing the analytics engine for a fitness tracking app.
# Every day, the app records a user's step count. At the end of the
# week (or month), your function analyses the data and returns a full
# statistics report — min, max, mean, median, mode, std dev, and range.
#
# 🎯 YOUR MISSION:
# 1) Write stats_report(data: list) → returns a dict of stats
# 2) Include: min, max, mean, median, mode, std_dev, range
# 3) Import the statistics module
# 4) Test with 10 realistic daily step counts
# 5) Print a nicely formatted report
#
# 💡 HINT: import statistics; statistics.median(data) does the heavy lifting.
#    statistics.mode(data) returns the most common value.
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
import statistics
import math

def stats_report(data: list) -> dict:
    """Return a comprehensive statistics dictionary for a list of numbers."""
    if not data:
        return {}

    n = len(data)
    sorted_data = sorted(data)
    mean_val    = sum(data) / n
    variance    = sum((x - mean_val) ** 2 for x in data) / n

    try:
        mode_val = statistics.mode(data)
    except statistics.StatisticsError:
        mode_val = None     # No unique mode (multimodal data)

    return {
        "count"   : n,
        "min"     : min(data),
        "max"     : max(data),
        "range"   : max(data) - min(data),
        "mean"    : round(mean_val, 1),
        "median"  : statistics.median(data),
        "mode"    : mode_val,
        "std_dev" : round(math.sqrt(variance), 1),
        "total"   : sum(data),
    }

# ── Test Data ────────────────────────────────────────
daily_steps = [8200, 10500, 7300, 12000, 9800, 6500, 11200, 8800, 9800, 7600]

report = stats_report(daily_steps)

print("=" * 50)
print("   👟  FITNESS TRACKER — 10-Day Step Report")
print("=" * 50)
print(f"\n  Data: {daily_steps}\n")
print("  ─────────────────────────────────────────")
print(f"  {'Days recorded':<20}: {report['count']}")
print(f"  {'Total steps':<20}: {report['total']:,}")
print(f"  {'Minimum':<20}: {report['min']:,}")
print(f"  {'Maximum':<20}: {report['max']:,}")
print(f"  {'Range':<20}: {report['range']:,}")
print(f"  {'Mean (average)':<20}: {report['mean']:,}")
print(f"  {'Median':<20}: {report['median']:,}")
print(f"  {'Mode':<20}: {report['mode'] if report['mode'] else 'No unique mode'}")
print(f"  {'Std Deviation':<20}: {report['std_dev']:,}")
print("  ─────────────────────────────────────────")

daily_goal = 10000
above_goal = sum(1 for s in daily_steps if s >= daily_goal)
print(f"\n  Days hitting 10,000+ goal: {above_goal} / {report['count']}")
goal_pct = above_goal / report['count'] * 100
print(f"  Goal achievement rate   : {goal_pct:.0f}%")
print("=" * 50)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ statistics module — median, mode, and more, no manual implementation needed
# ✅ Returning a dict — functions can return structured data, not just single values
# ✅ Type hints — stats_report(data: list) -> dict documents expected types
# ✅ Manual variance/std_dev — shows what statistics.stdev() does under the hood
#
# 🔗 BUILDS ON: Exercise 141 — function arguments and defaults
# 🚀 NEXT: Exercise 143 — The Recursive Counter
