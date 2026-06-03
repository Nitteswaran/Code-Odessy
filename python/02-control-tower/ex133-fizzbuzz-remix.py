# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 133: The FizzBuzz Remix
# MODULE: Control Tower | TOPIC: for loop, %, Multiple Conditions
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# The classic FizzBuzz is every developer's rite of passage — but
# your version has been upgraded. The interview panel wants to see
# prime detection AND perfect square recognition layered on top.
# Numbers 1–50, all rules applied simultaneously, all symbols combined.
#
# 🎯 YOUR MISSION:
# 1) Loop through 1–50
# 2) FizzBuzz: "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both
# 3) ★ for prime numbers (write is_prime())
# 4) □ for perfect squares (write is_perfect_square())
# 5) Combine all markers when multiple rules apply (e.g. "Fizz★□")
#
# 💡 HINT: Build the output string by concatenating labels:
#    label = ""; if divisible by 3: label += "Fizz"; etc.
#    if label is still "": label = str(n) — show the number itself.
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
    """Return True if n is a prime number."""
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

def is_perfect_square(n):
    """Return True if n is a perfect square."""
    root = int(math.sqrt(n))
    return root * root == n

print("=" * 60)
print("         ★  FIZZBUZZ REMIX — Numbers 1 to 50  ★")
print("  Legend: Fizz=÷3  Buzz=÷5  ★=prime  □=perfect square")
print("=" * 60)

results = []
for n in range(1, 51):
    label = ""
    if n % 3 == 0:
        label += "Fizz"
    if n % 5 == 0:
        label += "Buzz"
    if is_prime(n):
        label += "★"
    if is_perfect_square(n):
        label += "□"
    if not label:
        label = str(n)
    results.append(f"{n:>3}: {label}")

# Print in 2 columns
half = len(results) // 2
for left, right in zip(results[:half], results[half:]):
    print(f"  {left:<22}  {right}")
if len(results) % 2:
    print(f"  {results[-1]}")

print("=" * 60)
primes_found = [n for n in range(1, 51) if is_prime(n)]
squares_found = [n for n in range(1, 51) if is_perfect_square(n)]
print(f"  Primes found        : {len(primes_found)} → {primes_found}")
print(f"  Perfect squares     : {squares_found}")
print("=" * 60)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Modulo % — n % 3 == 0 checks divisibility without any remainder
# ✅ Building output strings — start with "" and += each matching label
# ✅ is_prime() — trial division up to √n is an efficient primality test
# ✅ is_perfect_square() — compare int(√n)² == n to avoid floating-point errors
#
# 🔗 BUILDS ON: Exercise 132 — if/elif/else chains
# 🚀 NEXT: Exercise 134 — The Number Guesser
