# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 137: The Prime Patrol
# MODULE: Control Tower | TOPIC: for loop, Functions, Boolean Return
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're the prime number patrol officer for Number City. Your job is
# to identify every prime under 200, find the rare twin primes (pairs
# just 2 apart), and compile the full report for the chief. Suspicious
# composites — numbers that look prime but aren't — will be exposed.
#
# 🎯 YOUR MISSION:
# 1) Write is_prime(n) — return True if n is prime
# 2) Find all primes under 200 and count them
# 3) Find twin primes (pairs differing by 2, e.g. 11 and 13)
# 4) Find the largest prime under 200
# 5) Fun fact: display the sum of all primes found
#
# 💡 HINT: Trial division: check divisibility up to int(math.sqrt(n)).
#    For twin primes: if is_prime(n) and is_prime(n+2), it's a twin pair.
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
import math

def is_prime(n):
    """Return True if n is prime, False otherwise."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

LIMIT = 200

# All primes under LIMIT
primes = [n for n in range(2, LIMIT) if is_prime(n)]

# Twin primes
twin_pairs = [(n, n + 2) for n in range(2, LIMIT - 2)
              if is_prime(n) and is_prime(n + 2)]

largest_prime = primes[-1]
prime_sum     = sum(primes)

print("=" * 58)
print("   🚔  PRIME PATROL — All Primes Under 200")
print("=" * 58)

# Print all primes in rows of 10
print("\n  ── All Primes ─────────────────────────────────────")
for i, p in enumerate(primes):
    end_char = "\n" if (i + 1) % 10 == 0 else "  "
    print(f"{p:>4}", end=end_char)
if len(primes) % 10 != 0:
    print()

print()
print(f"  Count of primes under 200 : {len(primes)}")
print(f"  Largest prime under 200   : {largest_prime}")
print(f"  Sum of all primes         : {prime_sum:,}")

print("\n  ── Twin Primes (differ by 2) ────────────────────")
for pair in twin_pairs:
    print(f"    {pair[0]:>3} & {pair[1]:<3}", end="    ")
print()
print(f"\n  Twin prime pairs found : {len(twin_pairs)}")

# Bonus: Goldbach's conjecture check (every even > 2 is sum of 2 primes)
print("\n  ── Goldbach Spot Check (even = prime + prime) ──")
prime_set = set(primes)
for even in [10, 28, 48, 100]:
    for p in primes:
        if p > even:
            break
        if (even - p) in prime_set:
            print(f"    {even} = {p} + {even - p}")
            break

print("=" * 58)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ is_prime() — trial division to √n is both correct and efficient
# ✅ Boolean return — a function that returns True/False is a predicate function
# ✅ List comprehension with function — [n for n in range(...) if is_prime(n)]
# ✅ Twin prime detection — test n and n+2 together in one loop
#
# 🔗 BUILDS ON: Exercise 136 — functions and while loops
# 🚀 NEXT: Exercise 138 — The Pattern Weaver
