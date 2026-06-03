# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 174: The OS Navigator
# MODULE: Module Marketplace | TOPIC: os module, pathlib
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building WorkspaceProbe — a dev tool that inspects the project workspace
# without you ever leaving the Python REPL. It tells you where you are, what's nearby,
# checks if critical files exist, reads environment secrets safely, and builds
# platform-safe paths so your code works on Windows, Mac, and Linux alike.
#
# 🎯 YOUR MISSION:
# 1) os.getcwd() — print current working directory
# 2) os.listdir() — list files and directories in a given path
# 3) os.path.exists() — check if a specific file or directory exists
# 4) os.path.join() — build cross-platform paths safely (never with string +)
# 5) os.path.getsize() — file size in bytes
# 6) os.environ.get() — read environment variables with safe defaults
# 7) pathlib.Path — show the modern object-oriented alternative to os.path
#
# 💡 HINT: os.path.join("home", "user", "file.txt") works on ALL platforms;
#    "home" + "/" + "user" breaks on Windows.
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
from pathlib import Path

print("═" * 60)
print("  🔭  WORKSPACEPROBE — OS Navigator")
print("═" * 60)

# ── STEP 1: Current working directory ─────────────────────────────────────────
cwd = os.getcwd()
print(f"\n  📍  CURRENT LOCATION:")
print(f"  os.getcwd() → {cwd}")

# os.path functions to dissect the path
print(f"  Basename    → {os.path.basename(cwd)}")    # Last component
print(f"  Dirname     → {os.path.dirname(cwd)}")     # Everything except last

# ── STEP 2: List contents of a directory ──────────────────────────────────────
target = "/home/user/code-odyssey"
print(f"\n  📂  DIRECTORY CONTENTS: {target}")

if os.path.exists(target):
    entries = os.listdir(target)
    entries.sort()
    dirs  = [e for e in entries if os.path.isdir(os.path.join(target, e))]
    files = [e for e in entries if os.path.isfile(os.path.join(target, e))]
    print(f"  Folders ({len(dirs)})  : {dirs}")
    print(f"  Files   ({len(files)}) : {files}")
else:
    print(f"  (Directory not found — showing cwd contents instead)")
    entries = os.listdir(".")
    print(f"  Contents of '.': {sorted(entries)[:10]}")

# ── STEP 3: Check if files/directories exist ──────────────────────────────────
print(f"\n  🔍  EXISTENCE CHECKS:")
paths_to_check = [
    "/home/user/code-odyssey",
    "/home/user/code-odyssey/python",
    "/home/user/.bashrc",
    "/tmp",
    "/etc/hostname",
    "/nonexistent/path/file.txt",
]
for p in paths_to_check:
    exists  = os.path.exists(p)
    is_dir  = os.path.isdir(p)
    is_file = os.path.isfile(p)
    status  = "📁 dir" if is_dir else "📄 file" if is_file else "❌ not found"
    mark    = "✅" if exists else "  "
    print(f"  {mark} {status:<12} {p}")

# ── STEP 4: os.path.join() — safe path building ────────────────────────────────
print(f"\n  🔗  SAFE PATH BUILDING (os.path.join):")
parts = ["home", "user", "projects", "myapp", "config.yaml"]

# BAD: string concatenation breaks on Windows
bad_path  = "/".join(parts)   # "/home/user/projects/myapp/config.yaml"

# GOOD: os.path.join uses the correct OS separator
good_path = os.path.join(*parts)   # Works on Windows, Mac, Linux!

print(f"  String concat: {bad_path}  ← fragile!")
print(f"  os.path.join : {good_path}  ← cross-platform ✅")
print(f"  os.sep        = '{os.sep}'  (the platform's path separator)")

# ── STEP 5: File sizes ─────────────────────────────────────────────────────────
print(f"\n  📏  FILE SIZES:")
probe_dirs = ["/home/user/code-odyssey/python"]
for probe_dir in probe_dirs:
    if os.path.exists(probe_dir):
        for fname in sorted(os.listdir(probe_dir))[:5]:
            fpath = os.path.join(probe_dir, fname)
            if os.path.isfile(fpath):
                size = os.path.getsize(fpath)
                print(f"  {size:>8,} bytes  {fname}")

# ── STEP 6: Environment variables ─────────────────────────────────────────────
print(f"\n  🌿  ENVIRONMENT VARIABLES:")
# os.environ.get(key, default) — NEVER crashes; returns default if not set
home_dir  = os.environ.get("HOME", "/home/user")
user_name = os.environ.get("USER", "unknown")
shell     = os.environ.get("SHELL", "unknown")
path_val  = os.environ.get("PATH", "")
api_key   = os.environ.get("MY_API_KEY", "NOT_SET")   # Safe — no crash if missing

print(f"  HOME    = {home_dir}")
print(f"  USER    = {user_name}")
print(f"  SHELL   = {shell}")
print(f"  API_KEY = {api_key}  ← safely returns 'NOT_SET' instead of crashing")
print(f"  PATH contains {len(path_val.split(':'))} directories")

# ── STEP 7: pathlib.Path — the modern alternative ─────────────────────────────
print(f"\n  🆕  PATHLIB (modern, object-oriented):")
p = Path("/home/user/code-odyssey")

print(f"  Path object  : {p}")
print(f"  p.exists()   : {p.exists()}")
print(f"  p.is_dir()   : {p.is_dir()}")
print(f"  p.name       : {p.name}")       # Just the final component
print(f"  p.parent     : {p.parent}")     # Parent directory
print(f"  p.suffix     : {Path('file.py').suffix}")    # '.py'
print(f"  p.stem       : {Path('file.py').stem}")      # 'file'

# Path joining with / operator (elegant!)
subpath = p / "python" / "05-file-hacker"
print(f"  p / 'python' / '05-file-hacker' → {subpath}")
print(f"  Exists?      : {subpath.exists()}")

# Glob — find files matching a pattern
py_files = list(p.rglob("*.py"))
print(f"\n  p.rglob('*.py') found {len(py_files)} Python files")
for f in py_files[:3]:
    print(f"  → {f.relative_to(p)}")
if len(py_files) > 3:
    print(f"  ... and {len(py_files) - 3} more")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ os.path.join() — the only safe way to build file paths across platforms
# ✅ os.environ.get(key, default) — read env vars without crashing on missing keys
# ✅ pathlib.Path — the modern OOP approach; / operator joins paths elegantly
# ✅ os.path.exists() / isfile() / isdir() — always check before reading/writing
# ✅ Path.rglob("*.py") — recursive file search with wildcards in one line

# 🔗 BUILDS ON: Exercise 170 — os.walk(), os.path basics from File Hacker
# 🚀 NEXT: Exercise 175 — The Regex Surgeon
