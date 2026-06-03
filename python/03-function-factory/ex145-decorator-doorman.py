# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 145: The Decorator Doorman
# MODULE: Function Factory | TOPIC: Decorators, functools.wraps
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're adding cross-cutting concerns to a web application. Three
# things need to happen around every sensitive function: log the call,
# measure the time, and verify the user is authorized. The code inside
# those functions should stay clean — decorators handle the ceremony.
#
# 🎯 YOUR MISSION:
# 1) @log_call — logs function name and args each time it's called
# 2) @time_it — measures and prints execution time
# 3) @require_auth(user) — checks if user is in authorized list,
#    raises PermissionError if not
# 4) Stack multiple decorators on one function and show the order
#
# 💡 HINT: A decorator is a function that takes a function and returns
#    a new function. Use @functools.wraps(func) to preserve the original
#    function's name and docstring inside the wrapper.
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
import functools
import time

# ── Decorator 1: @log_call ────────────────────────────
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_str   = ", ".join(repr(a) for a in args)
        kwargs_str = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
        all_args   = ", ".join(filter(None, [args_str, kwargs_str]))
        print(f"  📋 LOG: {func.__name__}({all_args}) called")
        result = func(*args, **kwargs)
        print(f"  📋 LOG: {func.__name__} returned {result!r}")
        return result
    return wrapper

# ── Decorator 2: @time_it ─────────────────────────────
def time_it(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start  = time.perf_counter()
        result = func(*args, **kwargs)
        end    = time.perf_counter()
        print(f"  ⏱️  {func.__name__} took {(end - start) * 1000:.3f} ms")
        return result
    return wrapper

# ── Decorator 3: @require_auth(user) ─────────────────
AUTHORIZED_USERS = {"alice", "bob", "carol"}

def require_auth(user):
    """Factory: returns a decorator that checks if user is authorized."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if user.lower() not in AUTHORIZED_USERS:
                raise PermissionError(
                    f"  🚫 Access denied: '{user}' is not authorized to call {func.__name__}()"
                )
            print(f"  ✅ AUTH: '{user}' is authorized.")
            return func(*args, **kwargs)
        return wrapper
    return decorator

# ── Test functions ─────────────────────────────────────
print("=" * 52)
print("   🚪  DECORATOR DOORMAN — Guard Duty")
print("=" * 52)

@log_call
def add(a, b):
    """Add two numbers."""
    return a + b

@time_it
def slow_sum(n):
    """Sum integers up to n (intentionally unoptimised)."""
    total = 0
    for i in range(n):
        total += i
    return total

@log_call
@time_it
@require_auth("alice")
def secret_report(title):
    """Generate a classified report."""
    return f"[CLASSIFIED] Report: {title}"

print("\n  ── @log_call ────────────────────────────────")
add(3, 7)

print("\n  ── @time_it ─────────────────────────────────")
slow_sum(500_000)

print("\n  ── Stacked: @log_call @time_it @require_auth ──")
result = secret_report("Q2 Earnings")
print(f"  Result: {result}")

print("\n  ── @require_auth with unauthorized user ───")
@require_auth("mallory")
def restricted():
    return "you shouldn't see this"

try:
    restricted()
except PermissionError as e:
    print(e)

print("=" * 52)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Decorator pattern — a function that wraps another to add behaviour
# ✅ functools.wraps — preserves the wrapped function's __name__ and __doc__
# ✅ Decorator factory — require_auth(user) returns a decorator, enabling arguments
# ✅ Stacking decorators — @A @B @C on a function means A(B(C(func))) is called
#
# 🔗 BUILDS ON: Exercise 144 — lambda and higher-order functions
# 🚀 NEXT: Exercise 146 — The Generator Engine
