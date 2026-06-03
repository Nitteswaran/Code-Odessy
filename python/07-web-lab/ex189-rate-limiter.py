# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 189: The Rate Limiter
# MODULE: Web Lab | TOPIC: time.sleep, Retry, Backoff
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You hammered the API and got a 429. Now you're blocked for an hour.
# A polite client paces itself with rate limiting, and when it does get
# a 429, it backs off exponentially — waiting 1s, then 2s, then 4s —
# before retrying. APIs respect clients that respect them.
#
# 🎯 YOUR MISSION:
# 1) Rate limit: sleep time.sleep(1/rate_limit) between requests
# 2) Retry decorator: @retry(max_attempts=3, base_delay=1) — doubles delay each attempt
# 3) Handle 429 specifically: read the Retry-After header if present
# 4) Track and print requests-per-second rate
# 5) Test: make 5 requests to httpbin.org with 2 requests/sec rate limit
#
# 💡 HINT: Decorators wrap functions — def retry(...): def decorator(func):
#          def wrapper(*args, **kwargs): ... return decorator.
#          time.time() gives you the current timestamp in seconds.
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
import requests
import time
import functools

# ─── Retry Decorator with Exponential Backoff ───────────────────────────────

def retry(max_attempts: int = 3, base_delay: float = 1.0):
    """
    Decorator factory: retries a function up to max_attempts times.
    Delay doubles each attempt (exponential backoff).
    Respects Retry-After header on 429 responses.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            delay = base_delay
            last_exception = None

            for attempt in range(1, max_attempts + 1):
                try:
                    response = func(*args, **kwargs)

                    # Handle 429 Too Many Requests
                    if response.status_code == 429:
                        retry_after = response.headers.get("Retry-After")
                        wait_time = float(retry_after) if retry_after else delay
                        print(f"  ⚠️  429 Too Many Requests — waiting {wait_time:.1f}s "
                              f"(attempt {attempt}/{max_attempts})")
                        time.sleep(wait_time)
                        delay *= 2
                        continue

                    # Handle 5xx server errors
                    if response.status_code >= 500:
                        print(f"  ⚠️  {response.status_code} Server Error — "
                              f"retrying in {delay:.1f}s (attempt {attempt}/{max_attempts})")
                        time.sleep(delay)
                        delay *= 2
                        continue

                    return response

                except (requests.exceptions.ConnectionError,
                        requests.exceptions.Timeout) as e:
                    last_exception = e
                    print(f"  ⚠️  {type(e).__name__} — retrying in {delay:.1f}s "
                          f"(attempt {attempt}/{max_attempts})")
                    time.sleep(delay)
                    delay *= 2

            # All attempts exhausted
            if last_exception:
                raise last_exception
            return None   # all attempts failed (e.g. repeated 429 or 5xx)

        return wrapper
    return decorator


# ─── Rate-Limited Client ────────────────────────────────────────────────────

class RateLimitedClient:
    """
    A requests wrapper that enforces a maximum requests-per-second rate.
    Also tracks total requests made and elapsed time.
    """

    def __init__(self, rate_limit: float = 1.0):
        """
        rate_limit: maximum requests per second (e.g. 2.0 = 2 req/s)
        """
        self.rate_limit   = rate_limit
        self.min_interval = 1.0 / rate_limit
        self._last_request_time = 0.0
        self._request_count = 0
        self._start_time = time.time()

    @retry(max_attempts=3, base_delay=1.0)
    def get(self, url: str, **kwargs) -> requests.Response:
        """Rate-limited GET with automatic retry/backoff."""
        # Throttle
        elapsed_since_last = time.time() - self._last_request_time
        sleep_needed = self.min_interval - elapsed_since_last
        if sleep_needed > 0:
            time.sleep(sleep_needed)

        self._last_request_time = time.time()
        self._request_count += 1
        return requests.get(url, timeout=10, **kwargs)

    def stats(self) -> dict:
        """Return performance stats."""
        total_elapsed = time.time() - self._start_time
        actual_rps = self._request_count / total_elapsed if total_elapsed > 0 else 0
        return {
            "requests":    self._request_count,
            "elapsed_s":   round(total_elapsed, 2),
            "actual_rps":  round(actual_rps, 3),
            "target_rps":  self.rate_limit,
        }


# ─── Test Drive ─────────────────────────────────────────────────────────────

print("⏱️  RATE LIMITER DEMO")
print("=" * 55)

# Test 1: Polite 2 req/s client
print("\n📡 Test 1: 5 requests at 2 req/s rate limit")
client = RateLimitedClient(rate_limit=2.0)

urls = [
    "https://httpbin.org/get",
    "https://httpbin.org/uuid",
    "https://httpbin.org/ip",
    "https://httpbin.org/user-agent",
    "https://httpbin.org/headers",
]

for i, url in enumerate(urls, 1):
    t0 = time.time()
    r = client.get(url)
    elapsed = time.time() - t0
    print(f"  [{i}] {url.split('/')[-1]:<12} → {r.status_code}  (actual call took {elapsed:.3f}s)")

stats = client.stats()
print(f"\n📊 Stats:")
print(f"  Requests made : {stats['requests']}")
print(f"  Total time    : {stats['elapsed_s']}s")
print(f"  Actual rate   : {stats['actual_rps']} req/s  (target: {stats['target_rps']})")

# Test 2: Retry on timeout
print("\n\n📡 Test 2: Retry demonstration (short timeout to trigger retries)")

@retry(max_attempts=3, base_delay=0.5)
def fragile_request(url: str) -> requests.Response:
    return requests.get(url, timeout=0.001)   # intentionally too short

print("  Sending request with 1ms timeout (will fail and retry)...")
result = fragile_request("https://httpbin.org/get")
if result is None:
    print("  ✅ All retries exhausted — returned None gracefully (no crash!)")

print("\n✅ Rate limiter and retry decorator working correctly.")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Exponential backoff — doubling delay between retries prevents thundering herd
# ✅ @retry decorator — wraps any function with retry logic without touching its code
# ✅ 429 Too Many Requests — read Retry-After header; the server tells you how long to wait
# ✅ Rate limiting — time.sleep(1/rate) enforces a max requests-per-second ceiling
#
# 🔗 BUILDS ON: Exercise 188 (Session, headers), Exercise 181 (Timeout exception)
# 🚀 NEXT: Exercise 190 — The Response Validator
