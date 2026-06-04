# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 177: The Progress Bar
# MODULE: Module Marketplace | TOPIC: tqdm, Loop Progress
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your data processing script takes 10 seconds and gives zero feedback.
# Users can't tell if it crashed or is still working. The `tqdm` library
# transforms any silent loop into a professional progress indicator —
# add it around any iterable with almost no code change.
#
# 🎯 YOUR MISSION:
# 1) pip install tqdm  (shown as a comment)
# 2) Basic: for item in tqdm(range(100)): time.sleep(0.05)
# 3) Custom: tqdm(items, desc="Processing files", unit="file")
# 4) Nested bars: outer loop (batches) + inner loop (items per batch)
# 5) tqdm.write() to print messages without breaking the bar
# 6) Manual: with tqdm(total=100) as pbar: pbar.update(10)
#
# 💡 HINT: tqdm wraps any iterable — lists, generators, range — transparently.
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

# pip install tqdm

try:
    from tqdm import tqdm

    # ── 2: Basic tqdm wrap ────────────────────────────
    print("=== 2: Basic progress bar ===")
    for _ in tqdm(range(30), desc="Loading"):
        time.sleep(0.03)

    # ── 3: Custom description and unit ────────────────
    print("\n=== 3: Custom desc + unit ===")
    fake_files = [f"report_{i:04d}.csv" for i in range(1, 21)]

    results = []
    for filename in tqdm(fake_files, desc="Processing files", unit="file", colour="green"):
        time.sleep(0.05)
        results.append(f"done:{filename}")

    print(f"Processed {len(results)} files.")

    # ── 4: Nested progress bars ───────────────────────
    print("\n=== 4: Nested bars (batches + items) ===")
    BATCHES = 3
    ITEMS_PER_BATCH = 10

    outer = tqdm(range(BATCHES), desc="Batches", position=0, leave=True)
    for batch_num in outer:
        inner = tqdm(range(ITEMS_PER_BATCH), desc=f"  Batch {batch_num+1}",
                     position=1, leave=False)
        for item in inner:
            time.sleep(0.04)
        inner.close()
        outer.set_postfix({"last_batch": batch_num + 1})

    print("All batches complete.")

    # ── 5: tqdm.write() — safe print during progress ──
    print("\n=== 5: tqdm.write() (messages don't break bar) ===")
    items = range(20)
    for i in tqdm(items, desc="Scanning"):
        time.sleep(0.04)
        if i % 5 == 4:
            tqdm.write(f"  [checkpoint] completed item {i+1}")

    # ── 6: Manual tqdm with pbar.update() ────────────
    print("\n=== 6: Manual control ===")
    chunk_sizes = [10, 25, 15, 30, 20]   # total = 100

    with tqdm(total=100, desc="Uploading", unit="%", colour="cyan") as pbar:
        for chunk in chunk_sizes:
            time.sleep(0.3)
            pbar.update(chunk)
            pbar.set_postfix({"chunk": chunk})

    print("Upload complete!")

    # ── Bonus: tqdm around a generator ────────────────
    print("\n=== Bonus: wrapping a generator ===")
    def simulate_stream(n):
        for i in range(n):
            time.sleep(0.03)
            yield i * i

    total = 0
    for value in tqdm(simulate_stream(20), total=20, desc="Streaming", unit="event"):
        total += value

    print(f"Stream sum: {total}")

except ImportError:
    print("tqdm is not installed.")
    print("Install it with:  pip install tqdm")
    print()
    print("Here is what the code would do:")
    print()
    print("  # Basic wrap — just replace range(...) with tqdm(range(...))")
    print("  for _ in tqdm(range(100), desc='Loading'):")
    print("      time.sleep(0.05)")
    print()
    print("  # Custom unit")
    print("  for f in tqdm(files, desc='Processing files', unit='file'):")
    print("      process(f)")
    print()
    print("  # Nested bars")
    print("  for batch in tqdm(batches, desc='Batches', position=0):")
    print("      for item in tqdm(batch, desc='Items', position=1, leave=False):")
    print("          process(item)")
    print()
    print("  # tqdm.write — safe messages during a progress bar")
    print("  tqdm.write('Checkpoint reached')")
    print()
    print("  # Manual update")
    print("  with tqdm(total=100) as pbar:")
    print("      pbar.update(25)   # call as many times as needed")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ tqdm wrapping — replace bare iterable with tqdm(iterable) for instant progress
# ✅ desc / unit — label what is being counted for readable output
# ✅ nested bars — position= and leave= control stacking of multiple bars
# ✅ tqdm.write() — print to stdout without corrupting the progress display
# ✅ manual mode — total= + pbar.update(n) for non-iterable work
#
# 🔗 BUILDS ON: Exercise 176 — Terminal styling; loops from Module 02
# 🚀 NEXT: Exercise 178 — The QR Code Maker
