# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 146: The Generator Engine
# MODULE: Function Factory | TOPIC: Generators, yield, next()
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your data pipeline processes millions of log records. Loading them
# all into memory at once would crash the server in seconds. Generators
# are the solution: they produce one value at a time, on demand, like
# a factory floor that only builds what's ordered — nothing more.
#
# 🎯 YOUR MISSION:
# 1) infinite_fibonacci() — yield Fibonacci numbers forever
# 2) take(n, gen) — consume the first n values from any generator
# 3) countdown_gen(n) — generator version of countdown
# 4) file_reader_gen(lines) — simulate reading a huge file line by line
# 5) Show the memory efficiency concept with a comparison
#
# 💡 HINT: A generator function uses yield instead of return.
#    Each time next() is called, execution resumes from the last yield.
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
import sys

# 1) Infinite Fibonacci generator
def infinite_fibonacci():
    """Yield Fibonacci numbers indefinitely."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# 2) take() — pull first n values from any generator
def take(n, gen):
    """Return a list of the first n values from a generator."""
    result = []
    for _ in range(n):
        result.append(next(gen))
    return result

# 3) countdown_gen — generator version
def countdown_gen(n):
    """Yield countdown from n to 0."""
    while n >= 0:
        yield n
        n -= 1

# 4) Simulate file reader
def file_reader_gen(lines):
    """Yield one line at a time from a list (simulates reading a huge file)."""
    for line_no, line in enumerate(lines, start=1):
        yield line_no, line.strip()

# ── Demo ──────────────────────────────────────────────
print("=" * 54)
print("   ⚙️   GENERATOR ENGINE — Lazy Evaluation Demo")
print("=" * 54)

# Infinite Fibonacci — safe because take() limits it
print("\n  ── infinite_fibonacci() — first 15 values ─────")
fib_gen = infinite_fibonacci()
fibs    = take(15, fib_gen)
print(f"  {fibs}")
print(f"  Next value (16th): {next(fib_gen)}")

# countdown_gen
print("\n  ── countdown_gen(7) ───────────────────────────")
for val in countdown_gen(7):
    print(f"    {val}", end=" ")
print()

# file_reader_gen
print("\n  ── file_reader_gen() ──────────────────────────")
fake_file = [
    "ERROR 2026-06-03 Connection timeout",
    "INFO  2026-06-03 Request received",
    "WARN  2026-06-03 Memory above 80%",
    "INFO  2026-06-03 Response sent: 200 OK",
    "ERROR 2026-06-03 Database query failed",
]
reader = file_reader_gen(fake_file)
for line_no, content in reader:
    level = content.split()[0]
    marker = "🔴" if level == "ERROR" else "🟡" if level == "WARN" else "🟢"
    print(f"    Line {line_no}: {marker} {content}")

# Memory efficiency comparison
print("\n  ── Memory Comparison ──────────────────────────")
N = 1_000_000
list_mem = sys.getsizeof(list(range(N)))
gen_mem  = sys.getsizeof(x for x in range(N))
print(f"  list(range({N:,}))  → {list_mem / 1024:.0f} KB")
print(f"  generator same range → {gen_mem} bytes  🎯")
print(f"  Generator uses ~{list_mem // gen_mem}x LESS memory!")

print("=" * 54)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ yield — pauses a function and returns a value; resumes on next() call
# ✅ Generator vs list — generators produce values lazily, saving huge amounts of RAM
# ✅ Infinite generators — safe when paired with take() or a stopping condition
# ✅ next() — manually pulls the next value out of any generator
#
# 🔗 BUILDS ON: Exercise 145 — decorators and higher-order functions
# 🚀 NEXT: Exercise 147 — The Unpacker
