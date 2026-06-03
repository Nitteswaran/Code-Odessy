# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 148: The Inner Sanctum
# MODULE: Function Factory | TOPIC: Closures, Nested Functions
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building a security system with nested access levels.
# Inner functions can access their parent's variables even after
# the parent has returned — this is a closure. Python "remembers"
# the creation context, locking in the values like a sealed vault.
#
# 🎯 YOUR MISSION:
# 1) make_multiplier(x): returns a function that multiplies its argument by x
# 2) double = make_multiplier(2), triple = make_multiplier(3) — show they're independent
# 3) make_counter(start=0): returns increment(), decrement(), reset(), get() — sharing hidden state
# 4) make_password_checker(correct_pw): returns a verifier function
# 5) Demonstrate each closure "remembers" its creation values
#
# 💡 HINT: Use nonlocal inside the inner function to modify a variable from the enclosing scope.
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

# ── 1 & 2: make_multiplier ───────────────────────────
def make_multiplier(x):
    """Returns a closure that multiplies any value by x."""
    def multiplier(value):
        return value * x        # x is "closed over" from the outer scope
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print("=== Multiplier Closures ===")
print(f"double(7)  = {double(7)}")   # 14
print(f"triple(7)  = {triple(7)}")   # 21
print(f"double(10) = {double(10)}")  # 20  — completely independent of triple


# ── 3: make_counter with shared hidden state ─────────
def make_counter(start=0):
    """Returns a bundle of functions that share private state."""
    count = start          # lives in the closure, invisible from outside

    def increment(step=1):
        nonlocal count
        count += step
        return count

    def decrement(step=1):
        nonlocal count
        count -= step
        return count

    def reset():
        nonlocal count
        count = start
        return count

    def get():
        return count

    return increment, decrement, reset, get

inc, dec, rst, get = make_counter(start=10)

print("\n=== Counter Closure ===")
print(f"start        : {get()}")     # 10
print(f"inc()        : {inc()}")     # 11
print(f"inc(5)       : {inc(5)}")    # 16
print(f"dec(3)       : {dec(3)}")    # 13
print(f"reset()      : {rst()}")     # 10
print(f"get()        : {get()}")     # 10

# Two counters are completely independent:
inc_a, _, _, get_a = make_counter(0)
inc_b, _, _, get_b = make_counter(100)
inc_a(); inc_a()
print(f"\ncounter_a={get_a()}  counter_b={get_b()}")  # 2  100


# ── 4: make_password_checker ─────────────────────────
def make_password_checker(correct_pw):
    """Returns a verifier that knows the password but never exposes it."""
    attempts = [0]          # list trick — mutable container in closure

    def check(pw):
        attempts[0] += 1
        if pw == correct_pw:
            return f"Access granted (attempt #{attempts[0]})"
        return f"Wrong password (attempt #{attempts[0]})"

    return check

vault = make_password_checker("OpenSesame42")

print("\n=== Password Checker Closure ===")
print(vault("hello"))           # Wrong password (attempt #1)
print(vault("password123"))     # Wrong password (attempt #2)
print(vault("OpenSesame42"))    # Access granted  (attempt #3)

# The password itself is never accessible from outside:
# print(vault.correct_pw)  → AttributeError — it's sealed in the closure

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ closure — an inner function that captures variables from its enclosing scope
# ✅ nonlocal — keyword needed to rebind (not just read) an enclosing variable
# ✅ hidden state — closures provide encapsulation without a full class
# ✅ independence — each call to the factory creates a fresh, separate closure
#
# 🔗 BUILDS ON: Exercise 147 — Unpacker (argument handling)
# 🚀 NEXT: Exercise 149 — Pure Functions
