# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 136: The ATM Machine
# MODULE: Control Tower | TOPIC: while loop, Functions, Conditionals
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're simulating the software inside a real ATM. It must handle
# PIN authentication with lockout, a full transaction menu, balance
# checks, deposits, and withdrawals — all with proper validation.
# Every transaction gets logged. Banks don't forgive bugs.
#
# 🎯 YOUR MISSION:
# 1) balance = 1000.00, PIN = "1234"
# 2) PIN authentication with 3 attempts max (lock on failure)
# 3) while loop menu: [1] Check balance, [2] Deposit, [3] Withdraw, [4] Exit
# 4) Validate withdrawal (can't exceed balance, must be positive)
# 5) Log every transaction in a list
# 6) Show running balance after each operation
#
# 💡 HINT: Define helper functions: check_balance(), deposit(amt), withdraw(amt)
#    Store transactions as strings: transactions.append(f"Deposit: +${amt:.2f}")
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
CORRECT_PIN  = "1234"
MAX_PIN_TRIES = 3

balance      = 1000.00
transactions = []

def check_balance():
    print(f"\n  💰 Current Balance: ${balance:,.2f}")

def deposit(amount):
    global balance
    if amount <= 0:
        print("  ⚠️  Deposit amount must be positive.")
        return
    balance += amount
    transactions.append(f"Deposit    : +${amount:,.2f}  → Balance: ${balance:,.2f}")
    print(f"  ✅ Deposited ${amount:,.2f}.  New balance: ${balance:,.2f}")

def withdraw(amount):
    global balance
    if amount <= 0:
        print("  ⚠️  Withdrawal amount must be positive.")
        return
    if amount > balance:
        print(f"  ❌ Insufficient funds. Balance: ${balance:,.2f}")
        return
    balance -= amount
    transactions.append(f"Withdrawal : -${amount:,.2f}  → Balance: ${balance:,.2f}")
    print(f"  ✅ Dispensing ${amount:,.2f}.  New balance: ${balance:,.2f}")

# ── PIN Authentication ────────────────────────────
print("=" * 44)
print("   🏦  FIRST NATIONAL BANK — ATM TERMINAL")
print("=" * 44)

authenticated = False
for attempt in range(1, MAX_PIN_TRIES + 1):
    pin = input(f"\n  Enter PIN (attempt {attempt}/{MAX_PIN_TRIES}): ")
    if pin == CORRECT_PIN:
        authenticated = True
        break
    remaining = MAX_PIN_TRIES - attempt
    if remaining > 0:
        print(f"  ❌ Incorrect PIN. {remaining} attempt(s) remaining.")

if not authenticated:
    print("\n  🔒 Card locked. Please contact your bank.")
    exit()

print("\n  ✅ PIN accepted. Welcome!")

# ── Main Menu ─────────────────────────────────────
while True:
    print()
    print("  ─────────────────────────────────────")
    print("  [1] Check Balance  [2] Deposit")
    print("  [3] Withdraw       [4] Exit")
    print("  ─────────────────────────────────────")
    choice = input("  Select option: ").strip()

    if choice == "1":
        check_balance()
    elif choice == "2":
        try:
            amt = float(input("  Deposit amount: $"))
            deposit(amt)
        except ValueError:
            print("  ⚠️  Invalid amount.")
    elif choice == "3":
        try:
            amt = float(input("  Withdraw amount: $"))
            withdraw(amt)
        except ValueError:
            print("  ⚠️  Invalid amount.")
    elif choice == "4":
        print("\n  ── Transaction History ────────────────")
        if transactions:
            for t in transactions:
                print(f"    {t}")
        else:
            print("    No transactions this session.")
        print(f"\n  Final balance: ${balance:,.2f}")
        print("  Thank you for banking with us! 👋")
        break
    else:
        print("  ⚠️  Invalid option. Choose 1–4.")

print("=" * 44)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ global — declares that a function should modify the outer scope variable
# ✅ Helper functions — break a large program into small, focused pieces
# ✅ Menu loop — while True with a "4. Exit" option that breaks out cleanly
# ✅ Transaction log — a list of strings that records every operation for review
#
# 🔗 BUILDS ON: Exercise 135 — nested loops and formatting
# 🚀 NEXT: Exercise 137 — The Prime Patrol
