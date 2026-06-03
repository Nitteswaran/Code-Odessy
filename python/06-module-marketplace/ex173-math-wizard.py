# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 173: The Math Wizard
# MODULE: Module Marketplace | TOPIC: math module
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're coding the computation engine for EngineCalc Pro — a scientific calculator
# used by civil engineers, architects, and physics students. It needs everything:
# geometry for blueprints, logarithms for signal analysis, trig for structural loads.
# Python's math module is your toolbox. Today you fill it to the brim.
#
# 🎯 YOUR MISSION:
# 1) Circle calculations: area and circumference using math.pi
# 2) Hypotenuse using math.sqrt and math.pow
# 3) math.log(x, base) and math.log10() for logarithms
# 4) math.ceil(), math.floor(), math.trunc() for rounding variants
# 5) math.sin(), math.cos() in degrees (convert with math.radians())
# 6) Build a compute(operation, *args) dispatcher function
#
# 💡 HINT: math.sin() takes RADIANS — use math.radians(degrees) to convert first!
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
import math

print("═" * 55)
print("  🧮  ENGINECALC PRO — Math Module")
print("═" * 55)

# ── STEP 1: Circle geometry ────────────────────────────────────────────────────
def circle_stats(radius):
    area          = math.pi * math.pow(radius, 2)   # π r²
    circumference = 2 * math.pi * radius            # 2πr
    return area, circumference

print(f"\n  ⭕  CIRCLE CALCULATIONS:")
for r in [1, 5, 10, 42]:
    area, circ = circle_stats(r)
    print(f"  r={r:<4} → area={area:>10.4f}  circumference={circ:>10.4f}")

print(f"\n  math.pi = {math.pi}")
print(f"  math.e  = {math.e}  (Euler's number)")
print(f"  math.tau = {math.tau}  (2π — full circle in radians)")

# ── STEP 2: Hypotenuse ────────────────────────────────────────────────────────
def hypotenuse(a, b):
    return math.sqrt(math.pow(a, 2) + math.pow(b, 2))
    # or: return math.hypot(a, b)  ← one-liner built-in!

print(f"\n  📐  PYTHAGOREAN THEOREM (hypotenuse):")
triangles = [(3, 4), (5, 12), (8, 15), (7, 24)]
for a, b in triangles:
    c = hypotenuse(a, b)
    # math.hypot is more accurate for edge cases
    c2 = math.hypot(a, b)
    print(f"  a={a:<3} b={b:<3} → c={c:.4f}  (math.hypot={c2:.4f})")

# ── STEP 3: Logarithms ────────────────────────────────────────────────────────
print(f"\n  📈  LOGARITHMS:")
x = 1000
print(f"  log₁₀(1000) = {math.log10(x)}")             # Should be 3.0
print(f"  log₂(1024)  = {math.log2(1024)}")           # Should be 10.0
print(f"  log(x,base) : log(8, 2)  = {math.log(8, 2)}")   # log base 2 of 8
print(f"  ln(e)       = {math.log(math.e):.6f}")       # Natural log = 1.0
print(f"  ln(e³)      = {math.log(math.e ** 3):.6f}")  # Should be 3.0

# Real use case: how many doublings to reach a target?
initial, target = 1, 1_000_000
doublings = math.ceil(math.log2(target / initial))
print(f"\n  💡 Doublings needed to reach {target:,} from {initial}: {doublings}")

# ── STEP 4: Rounding variants ─────────────────────────────────────────────────
print(f"\n  🔢  ROUNDING VARIANTS:")
values = [3.2, 3.7, -3.2, -3.7, 3.0]
print(f"  {'value':<8} {'floor':<8} {'ceil':<8} {'round':<8} {'trunc':<8}")
print(f"  {'─'*40}")
for v in values:
    print(f"  {v:<8} {math.floor(v):<8} {math.ceil(v):<8} {round(v):<8} {math.trunc(v):<8}")

print(f"\n  Key difference:")
print(f"  trunc(-3.7) = {math.trunc(-3.7)}  (toward zero)")
print(f"  floor(-3.7) = {math.floor(-3.7)}  (toward negative infinity)")

# ── STEP 5: Trigonometry in degrees ───────────────────────────────────────────
print(f"\n  📏  TRIGONOMETRY (in degrees):")
print(f"  {'Angle°':<10} {'sin':<12} {'cos':<12} {'tan':<12}")
print(f"  {'─'*46}")
for deg in [0, 30, 45, 60, 90]:
    rad  = math.radians(deg)
    s    = math.sin(rad)
    c    = math.cos(rad)
    t    = math.tan(rad) if deg != 90 else float("inf")
    print(f"  {deg:<10} {s:<12.6f} {c:<12.6f} {t:<12.6f}")

# Inverse trig: given sin ratio, find angle
sin_ratio = 0.5
angle_rad = math.asin(sin_ratio)
angle_deg = math.degrees(angle_rad)
print(f"\n  asin(0.5) = {angle_deg}° (as expected)")

# ── STEP 6: compute() dispatcher ──────────────────────────────────────────────
def compute(operation, *args):
    """Flexible math dispatcher — routes to the right math function."""
    ops = {
        "sqrt"    : lambda a: math.sqrt(a[0]),
        "pow"     : lambda a: math.pow(a[0], a[1]),
        "log"     : lambda a: math.log(a[0], a[1]) if len(a) > 1 else math.log(a[0]),
        "hyp"     : lambda a: math.hypot(*a),
        "circle"  : lambda a: (math.pi * a[0]**2, 2 * math.pi * a[0]),
        "sin"     : lambda a: math.sin(math.radians(a[0])),
        "cos"     : lambda a: math.cos(math.radians(a[0])),
        "factorial": lambda a: math.factorial(int(a[0])),
    }
    if operation not in ops:
        return f"Unknown operation: {operation}"
    return ops[operation](args)

print(f"\n  🖩  compute() DISPATCHER:")
print(f"  compute('sqrt', 144)       = {compute('sqrt', 144)}")
print(f"  compute('pow', 2, 10)      = {compute('pow', 2, 10)}")
print(f"  compute('log', 1000, 10)   = {compute('log', 1000, 10)}")
print(f"  compute('hyp', 3, 4)       = {compute('hyp', 3, 4)}")
print(f"  compute('sin', 45)         = {compute('sin', 45):.6f}")
print(f"  compute('factorial', 10)   = {compute('factorial', 10)}")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ math.pi, math.e, math.tau — fundamental constants available instantly
# ✅ math.radians() / math.degrees() — trig functions need radians; convert from degrees
# ✅ math.floor vs math.trunc — different for negative numbers (trunc goes toward zero)
# ✅ math.log(x, base) — any logarithm base; math.log10() and math.log2() are shortcuts
# ✅ *args dispatcher — using a dict of lambdas to route operations elegantly

# 🔗 BUILDS ON: Exercise 172 — datetime module (standard library patterns)
# 🚀 NEXT: Exercise 174 — The OS Navigator
