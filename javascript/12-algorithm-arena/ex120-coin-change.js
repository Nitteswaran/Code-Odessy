// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 120: The Coin Change
// MODULE: Algorithm Arena | TOPIC: Dynamic Programming
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// A futuristic vending machine uses an unusual set of coin denominations.
// Given a list of coin types and a target amount, find the fewest coins
// needed to make exact change. A greedy "always grab the biggest coin"
// strategy sounds sensible but fails for some denomination sets. Dynamic
// programming builds a perfect answer bottom-up, reusing solutions to
// smaller sub-problems to solve the larger one.
//
// 🎯 YOUR MISSION:
// 1) Create a dp array of size (amount + 1), filled with Infinity, dp[0] = 0
// 2) For each sub-amount from 1 to target:
//    for each coin type: if coin <= amount AND dp[amount - coin] + 1 < dp[amount],
//    update dp[amount]
// 3) Return dp[amount], or -1 if it is still Infinity (no solution)
// 4) Test: coins=[1,5,11], amount=15 → 3 coins (5+5+5)
// 5) Show WHY greedy fails for coins=[1,3,4], amount=6
//    (greedy picks 4+1+1=3 coins; DP finds 3+3=2 coins)
//
// 💡 HINT: dp[i] means "minimum coins to make amount i". Build it one step
//    at a time: dp[3] is solved before dp[6], so dp[6] can reuse dp[3].
//
// ────────────────────────────────────────────────────
// ✏️  YOUR CODE BELOW:
// ────────────────────────────────────────────────────




// ═══════════════════════════════════════════════════════
// 📖 ANSWER — Only peek after you've genuinely tried!
//
//
//
//
//
// ────────────────────────────────────────────────────

// --- Bottom-up Dynamic Programming solution ---
function coinChange(coins, amount) {
  // dp[i] = minimum number of coins to make exactly amount i
  const dp = new Array(amount + 1).fill(Infinity);
  dp[0] = 0;    // base case: 0 coins needed to make amount 0

  for (let subAmount = 1; subAmount <= amount; subAmount++) {
    for (const coin of coins) {
      if (coin <= subAmount) {
        // If we use this coin, we need 1 + however many coins make (subAmount - coin)
        const candidate = dp[subAmount - coin] + 1;
        if (candidate < dp[subAmount]) {
          dp[subAmount] = candidate;
        }
      }
    }
  }

  return dp[amount] === Infinity ? -1 : dp[amount];
}

// --- Greedy approach (for comparison — WRONG for some inputs) ---
function coinChangeGreedy(coins, amount) {
  const sortedCoins = [...coins].sort((a, b) => b - a);  // largest first
  let remaining = amount;
  let count = 0;

  for (const coin of sortedCoins) {
    const use = Math.floor(remaining / coin);
    count += use;
    remaining -= use * coin;
  }

  return remaining === 0 ? count : -1;
}

// --- Reconstruct which coins were actually used ---
function coinChangeWithCoins(coins, amount) {
  const dp       = new Array(amount + 1).fill(Infinity);
  const usedCoin = new Array(amount + 1).fill(-1);   // track which coin we chose
  dp[0] = 0;

  for (let subAmount = 1; subAmount <= amount; subAmount++) {
    for (const coin of coins) {
      if (coin <= subAmount && dp[subAmount - coin] + 1 < dp[subAmount]) {
        dp[subAmount] = dp[subAmount - coin] + 1;
        usedCoin[subAmount] = coin;
      }
    }
  }

  if (dp[amount] === Infinity) return { count: -1, coinsUsed: [] };

  // Trace back through usedCoin to find which coins were picked
  const coinsUsed = [];
  let remaining = amount;
  while (remaining > 0) {
    coinsUsed.push(usedCoin[remaining]);
    remaining -= usedCoin[remaining];
  }

  return { count: dp[amount], coinsUsed };
}

// --- Tests ---
const tests = [
  { coins: [1, 5, 11],  amount: 15,  expected: 3  },  // 5+5+5
  { coins: [1, 5, 6, 9],amount: 11,  expected: 2  },  // 5+6
  { coins: [2],          amount: 3,   expected: -1 },  // impossible
  { coins: [1, 2, 5],   amount: 11,  expected: 3  },  // 5+5+1
  { coins: [186,419,83,408], amount: 6249, expected: 20 },
];

console.log('Coin Change (DP):\n');
for (const { coins, amount, expected } of tests) {
  const result = coinChange(coins, amount);
  const icon = result === expected ? '✅' : '❌';
  console.log(`  ${icon} coins=[${coins}], amount=${amount} → ${result} (expected ${expected})`);
}

// --- Reconstruction demo ---
console.log('\nCoin breakdown:\n');
const { count, coinsUsed } = coinChangeWithCoins([1, 5, 11], 15);
console.log(`  coins=[1,5,11], amount=15 → ${count} coin(s): [${coinsUsed.join(', ')}]`);

// --- Greedy failure demonstration ---
console.log('\n── Why Greedy Fails for [1, 3, 4], amount=6 ──\n');
const greedyCoins  = [1, 3, 4];
const greedyAmount = 6;
const greedyResult = coinChangeGreedy(greedyCoins, greedyAmount);
const dpResult     = coinChange(greedyCoins, greedyAmount);
const { coinsUsed: dpCoins } = coinChangeWithCoins(greedyCoins, greedyAmount);

console.log(`  Greedy answer: ${greedyResult} coins  (picks 4, then 1+1  → [4,1,1])`);
console.log(`  DP answer:     ${dpResult} coins  (optimal: [${dpCoins.join(', ')}])`);
console.log(`  Greedy is wrong here because grabbing the biggest coin (4) cuts off`);
console.log(`  the more efficient path: 3+3 uses only 2 coins instead of 3.`);

// --- Show the full dp table for a small example ---
console.log('\n── DP Table for coins=[1,5,11], amount=15 ──\n');
const smallDP = new Array(16).fill(Infinity);
smallDP[0] = 0;
for (let i = 1; i <= 15; i++) {
  for (const c of [1, 5, 11]) {
    if (c <= i && smallDP[i - c] + 1 < smallDP[i]) smallDP[i] = smallDP[i - c] + 1;
  }
}
console.log('  Amount: ' + [...Array(16).keys()].map(i => String(i).padStart(3)).join(''));
console.log('  dp[i]:  ' + smallDP.map(v => (v === Infinity ? '  ∞' : String(v).padStart(3))).join(''));

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Dynamic programming — break the problem into overlapping sub-problems,
//    solve each once, store results to avoid recomputation
// ✅ Bottom-up DP — fill dp[0] first, then build dp[1], dp[2], …, dp[amount]
// ✅ Why greedy fails — locally optimal choices (biggest coin) are not always globally optimal
// ✅ Optimal substructure — dp[amount] = 1 + dp[amount - bestCoin] relies on sub-answers being optimal
//
// 🔗 BUILDS ON: Exercise 118 — Prime Sieve (pre-built tables of answers)
// 🚀 NEXT: You've completed the Algorithm Arena module! 🎉
