// ═══════════════════════════════════════════════════════
// 🏟️ EXERCISE 118: The Prime Sieve
// MODULE: Algorithm Arena | TOPIC: Sieve of Eratosthenes
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Around 240 BCE the Greek mathematician Eratosthenes described a beautifully
// simple algorithm for finding every prime up to a limit: start with all
// numbers marked "prime", then for each prime you find, cross off all its
// multiples — they can't be prime. What remains is the complete list.
// Two thousand years later it's still one of the most efficient sieves known.
//
// 🎯 YOUR MISSION:
// 1) sieve(n): create a boolean array of size n+1 (all true initially),
//    mark index 0 and 1 as false, then for each i starting at 2:
//    if still true, mark every multiple i*j as false
// 2) isPrime(n): return the sieve result for n
// 3) primeFactors(n): repeatedly divide n by the smallest prime factor
//    until n becomes 1 — collect all factors
// 4) Find all primes under 1000 and confirm the count is 168
// 5) primeFactors(360) → [2, 2, 2, 3, 3, 5]
//
// 💡 HINT: In the sieve inner loop you can start marking at i*i (not 2*i)
//    because smaller multiples were already crossed off by earlier primes.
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

// --- Sieve of Eratosthenes ---
// Returns an array of all prime numbers up to and including n.
function sieve(n) {
  if (n < 2) return [];

  // Start assuming every number is prime (true = still a candidate)
  const isPrimeFlag = new Array(n + 1).fill(true);
  isPrimeFlag[0] = false;
  isPrimeFlag[1] = false;

  for (let i = 2; i * i <= n; i++) {          // only need to go up to √n
    if (isPrimeFlag[i]) {
      // Cross off all multiples of i, starting at i² (smaller ones already done)
      for (let j = i * i; j <= n; j += i) {
        isPrimeFlag[j] = false;
      }
    }
  }

  // Collect all indices still marked true
  const primes = [];
  for (let i = 2; i <= n; i++) {
    if (isPrimeFlag[i]) primes.push(i);
  }
  return primes;
}

// Pre-compute primes up to a large limit for use by isPrime and primeFactors
const PRIMES_1000 = sieve(1000);
const PRIME_SET   = new Set(PRIMES_1000);

// --- O(1) primality check using the pre-computed set ---
function isPrime(n) {
  if (n < 2)    return false;
  if (n <= 1000) return PRIME_SET.has(n);
  // For larger numbers fall back to trial division
  for (const p of PRIMES_1000) {
    if (p * p > n) break;
    if (n % p === 0) return false;
  }
  return true;
}

// --- Prime factorisation by trial division using sieve primes ---
function primeFactors(n) {
  if (n <= 1) return [];
  const factors = [];

  for (const p of PRIMES_1000) {
    if (p * p > n) break;            // if p² > remaining n, n itself is prime
    while (n % p === 0) {
      factors.push(p);
      n /= p;
    }
  }

  if (n > 1) factors.push(n);        // remaining n is a prime factor
  return factors;
}

// --- Verify primes under 1000 ---
console.log('Primes under 1000:\n');
console.log(`  Count: ${PRIMES_1000.length} (should be 168) ${PRIMES_1000.length === 168 ? '✅' : '❌'}`);
console.log(`  First 10: [${PRIMES_1000.slice(0, 10).join(', ')}]`);
console.log(`  Last  10: [${PRIMES_1000.slice(-10).join(', ')}]`);

// --- isPrime spot checks ---
console.log('\nisPrime tests:\n');
const primeTests = [
  [2, true], [3, true], [4, false], [17, true],
  [100, false], [997, true], [998, false], [1009, true],
];
for (const [n, expected] of primeTests) {
  const result = isPrime(n);
  const icon = result === expected ? '✅' : '❌';
  console.log(`  ${icon} isPrime(${String(n).padStart(4)}) → ${result}`);
}

// --- Prime factorisation ---
console.log('\nPrime Factorisation:\n');
const factorTests = [360, 100, 1024, 997, 2310, 12];
for (const n of factorTests) {
  const factors = primeFactors(n);
  const product = factors.reduce((acc, f) => acc * f, 1);
  const verified = product === n ? '✅' : '❌';
  console.log(`  ${verified} primeFactors(${String(n).padStart(4)}) → [${factors.join(', ')}]  (${factors.join(' × ')} = ${product})`);
}

// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Sieve of Eratosthenes — O(n log log n) time, much faster than testing each number
// ✅ Boolean flag arrays — a simple array of true/false values powers the whole algorithm
// ✅ Starting inner loop at i² — avoids redundant work; 6=2×3 was already marked by 2
// ✅ Prime factorisation — every composite number is a unique product of primes (FTA)
//
// 🔗 BUILDS ON: Exercise 116 — Two Sum (using pre-computed data for O(1) lookup)
// 🚀 NEXT: Exercise 119 — Longest Palindrome
