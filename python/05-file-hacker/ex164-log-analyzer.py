# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 164: The Log Analyzer
# MODULE: File Hacker | TOPIC: File Reading, String Parsing, Counter
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your production server runs all night, and this morning something went very wrong.
# The on-call alert fired at 3 AM, and now it's your job to dig through the logs.
# You need to find: how many errors occurred, which hour had the most failures,
# and which error type is the main culprit. Time to be a log detective.
#
# 🎯 YOUR MISSION:
# 1) Generate a fake log file (write it) with entries like "2024-01-15 14:23:01 ERROR ConnectionTimeout"
# 2) Read and parse each line by splitting on spaces
# 3) Count INFO / WARNING / ERROR occurrences
# 4) Find the error-peak hour (most ERRORs in one hour)
# 5) Find the most common error type
# 6) Write a human-readable summary report to report.txt
#
# 💡 HINT: collections.Counter is perfect for counting repeated items.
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
from collections import Counter

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"

# ── STEP 1: Generate a fake log file ──────────────────────────────────────────
log_entries = [
    "2024-01-15 02:14:33 INFO  Server started successfully",
    "2024-01-15 02:15:01 INFO  Database connection established",
    "2024-01-15 02:31:44 INFO  Cache warmed up — 1,204 keys loaded",
    "2024-01-15 03:02:11 WARNING High memory usage detected: 87%",
    "2024-01-15 03:02:45 ERROR ConnectionTimeout connecting to redis-primary",
    "2024-01-15 03:03:01 ERROR ConnectionTimeout connecting to redis-primary",
    "2024-01-15 03:03:22 ERROR NullPointerException in PaymentService.charge()",
    "2024-01-15 03:04:08 ERROR ConnectionTimeout connecting to redis-replica",
    "2024-01-15 03:04:33 WARNING Retrying connection (attempt 2 of 3)",
    "2024-01-15 03:05:01 ERROR ConnectionTimeout connecting to redis-replica",
    "2024-01-15 03:05:17 ERROR DatabaseDeadlock in OrderRepository.save()",
    "2024-01-15 03:05:44 ERROR NullPointerException in PaymentService.charge()",
    "2024-01-15 03:06:00 ERROR ConnectionTimeout connecting to redis-primary",
    "2024-01-15 03:06:21 INFO  Failover initiated to backup database",
    "2024-01-15 03:07:03 ERROR OutOfMemoryError in ImageProcessor.resize()",
    "2024-01-15 03:08:15 ERROR ConnectionTimeout connecting to redis-primary",
    "2024-01-15 03:09:00 WARNING Memory freed — GC cycle complete",
    "2024-01-15 04:00:11 INFO  Scheduled maintenance completed",
    "2024-01-15 04:00:55 ERROR DatabaseDeadlock in CartService.checkout()",
    "2024-01-15 04:01:30 INFO  Service recovered — all checks passing",
    "2024-01-15 04:30:00 INFO  Backup completed successfully",
    "2024-01-15 05:00:00 INFO  Daily health check — status: degraded",
    "2024-01-15 05:00:15 WARNING Disk usage at 91%",
    "2024-01-15 06:00:00 INFO  Traffic ramp-up detected",
    "2024-01-15 06:12:44 ERROR NullPointerException in UserService.login()",
    "2024-01-15 07:00:00 INFO  Morning traffic peak started",
    "2024-01-15 07:30:22 INFO  Auto-scaling triggered — 3 new instances",
    "2024-01-15 08:00:00 INFO  All systems nominal",
]

with open(LOG_FILE, "w") as f:
    f.write("\n".join(log_entries) + "\n")

print(f"✅ {LOG_FILE} generated with {len(log_entries)} entries\n")

# ── STEP 2: Read and parse ─────────────────────────────────────────────────────
level_counts = Counter()
error_types  = Counter()
hour_errors  = Counter()

with open(LOG_FILE, "r") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split()
        # Format: DATE TIME LEVEL rest...
        date_str = parts[0]          # "2024-01-15"
        time_str = parts[1]          # "03:02:45"
        level    = parts[2]          # "ERROR", "INFO ", "WARNING"
        message  = " ".join(parts[3:])

        level_counts[level.strip()] += 1

        if level.strip() == "ERROR":
            hour = time_str.split(":")[0]           # "03"
            hour_errors[hour] += 1
            error_type = parts[3] if len(parts) > 3 else "Unknown"
            error_types[error_type] += 1

# ── STEP 3: Counts ─────────────────────────────────────────────────────────────
print("═" * 50)
print("📊  LOG LEVEL SUMMARY")
print("─" * 50)
for level in ["INFO", "WARNING", "ERROR"]:
    count = level_counts.get(level, 0)
    bar   = "█" * count
    print(f"  {level:<8} {bar} ({count})")

# ── STEP 4: Peak error hour ────────────────────────────────────────────────────
peak_hour, peak_count = hour_errors.most_common(1)[0]
print(f"\n⏰  ERROR PEAK HOUR: {peak_hour}:00 — {peak_count} errors")
print("  Errors by hour:")
for hour, count in sorted(hour_errors.items()):
    bar = "█" * count
    print(f"    {hour}:xx  {bar} ({count})")

# ── STEP 5: Most common error type ────────────────────────────────────────────
print(f"\n🐛  ERROR TYPE BREAKDOWN:")
for err_type, count in error_types.most_common():
    print(f"  {count}x  {err_type}")

top_error = error_types.most_common(1)[0]
print(f"\n🔴  MAIN CULPRIT: {top_error[0]} (occurred {top_error[1]} times)")

# ── STEP 6: Write summary report ──────────────────────────────────────────────
report = f"""
╔══════════════════════════════════════════╗
║         SERVER LOG ANALYSIS REPORT       ║
╚══════════════════════════════════════════╝

Date analyzed : 2024-01-15
Total entries : {sum(level_counts.values())}

LOG LEVEL COUNTS:
  INFO    : {level_counts.get('INFO', 0)}
  WARNING : {level_counts.get('WARNING', 0)}
  ERROR   : {level_counts.get('ERROR', 0)}

ERROR PEAK HOUR: {peak_hour}:00 ({peak_count} errors)

TOP ERROR TYPES:
"""
for err_type, count in error_types.most_common():
    report += f"  {count}x  {err_type}\n"

report += f"\nRECOMMENDATION: Investigate {top_error[0]} — primary failure source.\n"

with open(REPORT_FILE, "w") as f:
    f.write(report)

print(f"\n✅ Report written to {REPORT_FILE}")
print(report)
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ Line-by-line parsing — split() turns each log line into a list of fields
# ✅ Counter — auto-counts items, .most_common(n) gives top-N in one call
# ✅ String slicing for timestamps — split(":")[0] extracts the hour from "03:02:45"
# ✅ Counter.get(key, 0) — safe access with default value when key may be missing
# ✅ Writing formatted reports — build a multi-line string and write it to a file

# 🔗 BUILDS ON: Exercise 162 — CSV parsing, file read/write pipeline
# 🚀 NEXT: Exercise 165 — The Config File
