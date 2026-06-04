# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 180: The Scheduled Task
# MODULE: Module Marketplace | TOPIC: time module, Scheduling Pattern
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your server health monitor runs checks every 30 seconds forever,
# emailing alerts when thresholds are breached. First you'll build
# the timing loop manually with time.sleep to understand the pattern,
# then see how the `schedule` library makes it declarative and clean.
#
# 🎯 YOUR MISSION:
# 1) import time
# 2) Manual scheduler: while True loop, run_health_check(), time.sleep(interval)
# 3) Health checks: mock CPU%, memory%, disk% (random values)
# 4) Track run count and timestamps
# 5) pip install schedule  (shown as comment) + schedule library version
# 6) KeyboardInterrupt handler: print summary and exit gracefully
#
# 💡 HINT: time.strftime("%H:%M:%S") formats the current time as HH:MM:SS.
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
import time
import random
from datetime import datetime

# ── Mock metrics ─────────────────────────────────────
def get_cpu_percent():
    return round(random.uniform(5, 95), 1)

def get_memory_percent():
    return round(random.uniform(20, 90), 1)

def get_disk_percent():
    return round(random.uniform(30, 75), 1)

# ── Alert thresholds ─────────────────────────────────
THRESHOLDS = {"cpu": 80.0, "memory": 85.0, "disk": 90.0}

# ── Shared run log ────────────────────────────────────
run_log = []
alert_log = []

def run_health_check():
    """Execute one round of health checks and log results."""
    ts     = datetime.now().strftime("%H:%M:%S")
    cpu    = get_cpu_percent()
    memory = get_memory_percent()
    disk   = get_disk_percent()

    metrics = {"cpu": cpu, "memory": memory, "disk": disk}
    alerts  = {k: v for k, v in metrics.items() if v > THRESHOLDS[k]}

    run_log.append({"time": ts, **metrics})

    # Status bar
    cpu_bar  = "█" * int(cpu    / 5) + "░" * (20 - int(cpu    / 5))
    mem_bar  = "█" * int(memory / 5) + "░" * (20 - int(memory / 5))
    disk_bar = "█" * int(disk   / 5) + "░" * (20 - int(disk   / 5))

    print(f"\n[{ts}] Health Check #{len(run_log)}")
    print(f"  CPU    {cpu:>5.1f}%  [{cpu_bar}]  {'⚠ ALERT' if 'cpu'    in alerts else 'OK'}")
    print(f"  Memory {memory:>5.1f}%  [{mem_bar}]  {'⚠ ALERT' if 'memory' in alerts else 'OK'}")
    print(f"  Disk   {disk:>5.1f}%  [{disk_bar}]  {'⚠ ALERT' if 'disk'   in alerts else 'OK'}")

    for resource, value in alerts.items():
        msg = f"[ALERT] {resource.upper()} at {value}% (threshold {THRESHOLDS[resource]}%)"
        alert_log.append({"time": ts, "resource": resource, "value": value})
        print(f"  *** {msg} ***")

    return metrics


def print_summary():
    """Print a run summary when the scheduler exits."""
    if not run_log:
        print("\nNo checks were run.")
        return

    print("\n" + "═" * 44)
    print(f"{'SESSION SUMMARY':^44}")
    print("═" * 44)
    print(f"  Total checks run : {len(run_log)}")
    print(f"  Total alerts     : {len(alert_log)}")

    avg_cpu  = sum(r["cpu"]    for r in run_log) / len(run_log)
    avg_mem  = sum(r["memory"] for r in run_log) / len(run_log)
    avg_disk = sum(r["disk"]   for r in run_log) / len(run_log)

    print(f"  Avg CPU          : {avg_cpu:.1f}%")
    print(f"  Avg Memory       : {avg_mem:.1f}%")
    print(f"  Avg Disk         : {avg_disk:.1f}%")

    if alert_log:
        print(f"\n  Alert breakdown:")
        for alert in alert_log:
            print(f"    [{alert['time']}] {alert['resource'].upper()} = {alert['value']}%")

    print("═" * 44)


# ── 2 + 4: Manual scheduler with run count + timestamps
print("=" * 44)
print("APPROACH A: Manual scheduler (time.sleep)")
print("=" * 44)
print("Running 5 checks (2-second interval) …")
print("Press Ctrl+C to stop early.\n")

INTERVAL   = 2     # seconds between checks (shortened for demo; use 30 in production)
MAX_CHECKS = 5     # set to None for infinite loop

start_time = time.time()

try:
    check_count = 0
    while MAX_CHECKS is None or check_count < MAX_CHECKS:
        run_health_check()
        check_count += 1
        if MAX_CHECKS and check_count >= MAX_CHECKS:
            break
        time.sleep(INTERVAL)

except KeyboardInterrupt:
    print("\n\nCtrl+C received — stopping scheduler.")

finally:
    elapsed = time.time() - start_time
    print(f"\nScheduler ran for {elapsed:.1f}s")
    print_summary()


# ── 5: schedule library version ───────────────────────
print("\n" + "=" * 44)
print("APPROACH B: schedule library")
print("=" * 44)

# pip install schedule

try:
    import schedule

    print("schedule library found — demonstrating setup:\n")

    # Reset logs for clean demo
    run_log.clear()
    alert_log.clear()

    # Register jobs declaratively
    schedule.every(2).seconds.do(run_health_check)
    # In production you'd use:
    #   schedule.every(30).seconds.do(run_health_check)
    #   schedule.every().hour.do(generate_report)
    #   schedule.every().day.at("09:00").do(send_daily_digest)

    print("Scheduled: health check every 2 seconds")
    print("Running 3 ticks …\n")

    try:
        ticks = 0
        while ticks < 3:
            schedule.run_pending()
            time.sleep(0.5)
            if run_log and len(run_log) > ticks:
                ticks = len(run_log)

    except KeyboardInterrupt:
        print("\nCtrl+C — stopping.")

    finally:
        schedule.clear()
        print_summary()

except ImportError:
    print("schedule is not installed.")
    print("Install with: pip install schedule\n")
    print("Usage with schedule library:")
    print()
    print("  import schedule, time")
    print()
    print("  def job():")
    print("      run_health_check()")
    print()
    print("  schedule.every(30).seconds.do(job)")
    print("  schedule.every().hour.do(hourly_report)")
    print("  schedule.every().day.at('09:00').do(morning_digest)")
    print()
    print("  while True:")
    print("      schedule.run_pending()")
    print("      time.sleep(1)")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ time.sleep(n) — pauses execution for n seconds; the basis of all polling loops
# ✅ try/except/finally — KeyboardInterrupt lets you exit while loops gracefully
# ✅ manual scheduler — while True + sleep + counter is the simplest scheduling pattern
# ✅ schedule library — declarative job registration; separates "what" from "when"
# ✅ run summary — always track metrics so you can report on what happened
#
# 🔗 BUILDS ON: Exercise 179 — uuid (could generate run IDs); Exercise 172 — datetime
# 🚀 NEXT: Exercise 181 — Module 07: Web Lab
