# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 134: The Number Guesser
# MODULE: Control Tower | TOPIC: while, random, Hints
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# The AI in this guessing game is mischievous but fair. It picks a
# secret number and gives you hot/cold hints based on how close you
# are. It tracks every guess you make and judges your final performance.
# The fewer guesses you need, the higher your rank. Can you beat it?
#
# 🎯 YOUR MISSION:
# 1) Generate a random number 1–100
# 2) Use a while loop until the player guesses correctly
# 3) Count guesses
# 4) Hot/cold feedback: <10 away = 🔥 Hot, 10-25 = 🌡️ Warm, >25 = 🧊 Cold
# 5) Show the guess history at the end
# 6) Rate performance: ≤5 guesses = "Genius", ≤8 = "Sharp", ≤12 = "Good", else = "Keep practicing"
#
# 💡 HINT: distance = abs(secret - guess) gives the closeness.
#    Store guesses in a list: history.append(guess)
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
import random

secret  = random.randint(1, 100)
history = []

def temperature_hint(distance):
    if distance < 10:
        return "🔥 Hot!"
    elif distance <= 25:
        return "🌡️  Warm"
    else:
        return "🧊 Cold"

def performance_rating(guesses):
    if guesses <= 5:  return "🏆 GENIUS — You're a mind reader!"
    elif guesses <= 8:  return "🥇 SHARP — Excellent deduction!"
    elif guesses <= 12: return "🥈 GOOD — Solid guessing skills."
    else:               return "📚 Keep practicing — you'll get there!"

print("=" * 46)
print("   🎯  THE NUMBER GUESSER — Guess 1 to 100")
print("=" * 46)
print("  I've picked a secret number. Can you find it?\n")

while True:
    try:
        guess = int(input(f"  Guess #{len(history) + 1}: "))
        if not 1 <= guess <= 100:
            print("  ⚠️  Please guess between 1 and 100.")
            continue
    except ValueError:
        print("  ⚠️  Enter a whole number.")
        continue

    history.append(guess)
    distance = abs(secret - guess)

    if guess == secret:
        print(f"\n  ✅ CORRECT! The number was {secret}!")
        break
    elif guess < secret:
        print(f"  ↑  Too Low!  {temperature_hint(distance)}")
    else:
        print(f"  ↓  Too High! {temperature_hint(distance)}")

total_guesses = len(history)
print()
print("─" * 46)
print(f"  Secret number : {secret}")
print(f"  Your guesses  : {history}")
print(f"  Total guesses : {total_guesses}")
print()
print(f"  {performance_rating(total_guesses)}")
print("=" * 46)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ random.randint(a, b) — generates a random integer in range [a, b]
# ✅ abs() — absolute value gives distance regardless of direction
# ✅ while True + break — the loop runs forever until you explicitly break out
# ✅ List as history — append each guess to build a record of the session
#
# 🔗 BUILDS ON: Exercise 133 — for loops and conditions
# 🚀 NEXT: Exercise 135 — The Multiplication Grid
