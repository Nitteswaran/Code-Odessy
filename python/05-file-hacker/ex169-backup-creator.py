# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 169: The Backup Creator
# MODULE: File Hacker | TOPIC: File Operations, datetime, shutil, os
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You maintain a critical config file at a startup. One wrong edit and the whole
# platform goes down. You build an automatic backup system that timestamps every copy.
# When disaster strikes, you can roll back in seconds. The backup script also
# keeps disk usage in check by automatically deleting old backups beyond a limit.
#
# 🎯 YOUR MISSION:
# 1) import shutil, os, datetime
# 2) Create a source file to backup
# 3) Copy it with timestamp name: backup_2024-01-15_14-30-00.txt
# 4) List all backups, keep only the 3 most recent, delete older ones
# 5) Print a formatted backup status report
#
# 💡 HINT: shutil.copy2() copies the file AND preserves metadata like modification time.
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
import shutil
import os
import datetime
import time

SOURCE_FILE  = "production.config"
BACKUP_DIR   = "backups"
MAX_BACKUPS  = 3   # Keep only the N most recent backups

# ── STEP 2: Create source file and backup directory ───────────────────────────
os.makedirs(BACKUP_DIR, exist_ok=True)   # Create dir if it doesn't exist

config_content = """[database]
host     = db.prod.company.com
port     = 5432
name     = app_production
pool_min = 5
pool_max = 20

[cache]
host    = redis.prod.company.com
port    = 6379
ttl_sec = 3600

[server]
workers = 8
timeout = 30
log_level = WARNING
"""

with open(SOURCE_FILE, "w") as f:
    f.write(config_content)

file_size = os.path.getsize(SOURCE_FILE)
print(f"✅ Source file '{SOURCE_FILE}' created ({file_size} bytes)")

# ── STEP 3: Backup function ────────────────────────────────────────────────────
def create_backup(source_path, backup_dir):
    """Copy source to backup directory with timestamp in filename."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename  = os.path.basename(source_path)           # "production.config"
    name, ext = os.path.splitext(filename)              # "production", ".config"
    backup_name = f"backup_{timestamp}{ext}"            # "backup_2024-01-15_14-30-00.config"
    backup_path = os.path.join(backup_dir, backup_name)

    shutil.copy2(source_path, backup_path)    # copy2 preserves timestamps
    size = os.path.getsize(backup_path)
    print(f"  📁 Created: {backup_name} ({size} bytes)")
    return backup_path

# Simulate multiple backups over time (run backup 5 times)
print(f"\n🔄 Running 5 backup cycles (simulating time passing):")
created_backups = []
for i in range(5):
    # Slightly modify the source file to simulate a real change
    with open(SOURCE_FILE, "a") as f:
        f.write(f"# Backup cycle {i+1} marker\n")

    path = create_backup(SOURCE_FILE, BACKUP_DIR)
    created_backups.append(path)
    time.sleep(1.05)   # Ensure each backup gets a unique timestamp

print(f"\n  Total backups created: {len(created_backups)}")

# ── STEP 4: List backups, keep only MAX_BACKUPS most recent ───────────────────
def cleanup_backups(backup_dir, max_keep):
    """List all backups sorted by modification time, delete oldest beyond limit."""
    all_backups = []
    for fname in os.listdir(backup_dir):
        if fname.startswith("backup_"):
            fpath = os.path.join(backup_dir, fname)
            mtime = os.path.getmtime(fpath)             # Modification timestamp (float)
            all_backups.append((mtime, fpath, fname))

    # Sort newest first (descending by mtime)
    all_backups.sort(reverse=True)

    kept    = all_backups[:max_keep]
    deleted = all_backups[max_keep:]

    for _, fpath, fname in deleted:
        os.remove(fpath)
        print(f"  🗑️  Deleted old backup: {fname}")

    return kept, deleted

print(f"\n🧹 Cleanup: keeping only {MAX_BACKUPS} most recent backups...")
kept, deleted = cleanup_backups(BACKUP_DIR, MAX_BACKUPS)
print(f"  Kept: {len(kept)} | Deleted: {len(deleted)}")

# ── STEP 5: Print backup report ────────────────────────────────────────────────
print("\n" + "═" * 55)
print("  📋  BACKUP STATUS REPORT")
print("═" * 55)
print(f"  Source file  : {SOURCE_FILE}")
print(f"  Backup dir   : {BACKUP_DIR}/")
print(f"  Max backups  : {MAX_BACKUPS}")
print(f"  Deleted      : {len(deleted)} old backup(s)")
print(f"\n  CURRENT BACKUPS (newest first):")

total_size = 0
for i, (mtime, fpath, fname) in enumerate(kept, 1):
    size      = os.path.getsize(fpath)
    total_size += size
    dt_str    = datetime.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
    marker    = " ← LATEST" if i == 1 else ""
    print(f"  {i}. {fname}")
    print(f"     Created: {dt_str} | Size: {size} bytes{marker}")

print(f"\n  Total backup storage: {total_size} bytes")
print(f"  Disk status: ✅ Within limit")
print("═" * 55)

# ── BONUS: Restore a backup ────────────────────────────────────────────────────
def restore_backup(backup_path, destination):
    """Restore a backup — overwrites the destination."""
    shutil.copy2(backup_path, destination)
    print(f"\n♻️  Restored {os.path.basename(backup_path)} → {destination}")

if kept:
    latest_backup_path = kept[0][1]
    restore_backup(latest_backup_path, "restored.config")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ shutil.copy2() — copies a file including metadata (use copy() for just content)
# ✅ os.makedirs(exist_ok=True) — creates directory without crashing if it exists
# ✅ os.path.getmtime() — returns file's last-modified time as a Unix timestamp
# ✅ os.path.splitext() — splits "file.txt" into ("file", ".txt") for renaming
# ✅ os.remove() — permanently deletes a file (no trash/recycle bin!)

# 🔗 BUILDS ON: Exercise 161-168 — File operations across the module
# 🚀 NEXT: Exercise 170 — The Directory Mapper
