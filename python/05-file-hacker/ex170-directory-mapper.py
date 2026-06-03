# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 170: The Directory Mapper
# MODULE: File Hacker | TOPIC: os.walk(), os.path, File System
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building DevScan — a developer tool that maps any project directory
# exactly like the `tree` command, but with extra stats that tree can't give.
# When onboarding a new codebase, a quick scan tells you the whole story:
# how many Python files, how big the project is, what languages are used.
# Your tool will be every dev's first move in an unfamiliar repo.
#
# 🎯 YOUR MISSION:
# 1) import os
# 2) Walk the /home/user/code-odyssey directory using os.walk()
# 3) Print the folder structure with indentation (like the `tree` command)
# 4) Count: total files, total folders, total size in bytes/KB/MB
# 5) Show files grouped by extension (.py, .js, .html, etc.)
#
# 💡 HINT: os.walk() yields (root, dirs, files) tuples — use the depth from root
#    to calculate how much indentation to show.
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
import os
from collections import Counter, defaultdict

TARGET_DIR = "/home/user/code-odyssey"
MAX_DEPTH  = 3       # Limit tree depth so output stays readable
MAX_FILES  = 8       # Max files to show per directory in tree

# ── STEP 2 & 3: Walk and print tree ───────────────────────────────────────────
print("=" * 60)
print(f"🌲  DEVSCAN — Directory Map")
print(f"    Root: {TARGET_DIR}")
print("=" * 60)

total_files   = 0
total_folders = 0
total_size    = 0
ext_counter   = Counter()
large_files   = []

# os.walk() yields (dirpath, subdirs, filenames) for every folder
for root, dirs, files in os.walk(TARGET_DIR):
    # Calculate current depth relative to target
    rel_path = os.path.relpath(root, TARGET_DIR)
    depth    = 0 if rel_path == "." else rel_path.count(os.sep) + 1

    if depth > MAX_DEPTH:
        dirs.clear()   # Prune — stop descending deeper
        continue

    # Sort for consistent output
    dirs.sort()
    files.sort()

    # Print directory name
    if depth == 0:
        print(f"\n📁 {os.path.basename(TARGET_DIR)}/")
    else:
        indent = "    " * (depth - 1) + "├── "
        print(f"{indent}📁 {os.path.basename(root)}/")
        total_folders += 1

    # Print files in this directory
    shown = 0
    for fname in files:
        fpath = os.path.join(root, fname)

        # Gather stats
        try:
            fsize = os.path.getsize(fpath)
        except OSError:
            fsize = 0

        total_files += 1
        total_size  += fsize

        _, ext = os.path.splitext(fname)
        ext_counter[ext.lower() if ext else "(no ext)"] += 1

        if fsize > 50_000:   # Track files > 50KB
            large_files.append((fsize, fpath))

        # Print in tree (limited)
        if shown < MAX_FILES:
            file_indent = "    " * depth + "├── "
            size_str    = f"({fsize:,} B)" if fsize < 1024 else f"({fsize/1024:.1f} KB)"
            print(f"{file_indent}{fname}  {size_str}")
            shown += 1
        elif shown == MAX_FILES:
            remaining   = len(files) - MAX_FILES
            file_indent = "    " * depth + "└── "
            print(f"{file_indent}... and {remaining} more file(s)")
            shown += 1

# ── STEP 4: Totals ─────────────────────────────────────────────────────────────
def human_size(n_bytes):
    if n_bytes < 1024:
        return f"{n_bytes} B"
    elif n_bytes < 1024 ** 2:
        return f"{n_bytes / 1024:.1f} KB"
    elif n_bytes < 1024 ** 3:
        return f"{n_bytes / 1024**2:.1f} MB"
    else:
        return f"{n_bytes / 1024**3:.1f} GB"

print("\n" + "═" * 60)
print("  📊  PROJECT STATISTICS")
print("─" * 60)
print(f"  Total files    : {total_files:>6,}")
print(f"  Total folders  : {total_folders:>6,}")
print(f"  Total size     : {human_size(total_size):>10}")

# ── STEP 5: Files by extension ─────────────────────────────────────────────────
print(f"\n  📂  FILES BY EXTENSION:")
for ext, count in ext_counter.most_common():
    bar     = "█" * min(count, 30)
    pct     = count / total_files * 100 if total_files else 0
    label   = ext if ext != "(no ext)" else "(no ext)"
    print(f"  {label:<12} {bar:<30} {count:>4} ({pct:.1f}%)")

# Largest files
if large_files:
    large_files.sort(reverse=True)
    print(f"\n  📌  LARGEST FILES:")
    for size, path in large_files[:5]:
        rel = os.path.relpath(path, TARGET_DIR)
        print(f"  {human_size(size):>10}  {rel}")

print("═" * 60)
print(f"  ✅ Scan complete — {total_files} files in {total_folders} directories")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ os.walk() — yields (root, dirs, files) for every directory recursively
# ✅ dirs.clear() — modifying dirs in-place while walking stops descent into subdirs
# ✅ os.path.relpath() — converts absolute path to relative path from a base
# ✅ os.path.splitext() — separates filename from extension for easy counting
# ✅ Depth calculation — counting path separators tells you how deep you are in a tree

# 🔗 BUILDS ON: Exercise 169 — os module, file operations, shutil
# 🚀 NEXT: Exercise 171 — The Random Mission (Module Marketplace begins!)
