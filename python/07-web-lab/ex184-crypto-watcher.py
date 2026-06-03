# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 184: The Crypto Watcher
# MODULE: Web Lab | TOPIC: requests, Formatting, Loop
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your trading desk needs a live crypto terminal — no Bloomberg subscription
# required. CoinGecko's free API requires no key and updates every minute.
# You'll build a colored price ticker that flashes green for gains and red
# for losses, and alerts you the moment Bitcoin drops below your price target.
#
# 🎯 YOUR MISSION:
# 1) Fetch: https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,dogecoin&vs_currencies=usd&include_24hr_change=true
# 2) Parse prices and 24-hour percentage change for each coin
# 3) Show 📈 if positive change, 📉 if negative change
# 4) ANSI color: green for positive, red for negative change
# 5) Run in a loop every 30s (Ctrl+C to exit cleanly)
# 6) Alert if BTC drops below a user-defined threshold
#
# 💡 HINT: ANSI colors: "\033[32m" = green, "\033[31m" = red, "\033[0m" = reset.
#          Use time.sleep(30) between loops and catch KeyboardInterrupt to exit.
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
import os

# ANSI color codes
GREEN  = "\033[32m"
RED    = "\033[31m"
YELLOW = "\033[33m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

API_URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=bitcoin,ethereum,dogecoin"
    "&vs_currencies=usd"
    "&include_24hr_change=true"
)

COIN_NAMES = {
    "bitcoin":  ("Bitcoin",  "BTC", "₿"),
    "ethereum": ("Ethereum", "ETH", "Ξ"),
    "dogecoin": ("Dogecoin", "DOGE", "Ð"),
}

def fetch_prices() -> dict | None:
    """Fetch current prices from CoinGecko. Returns raw JSON or None."""
    try:
        r = requests.get(API_URL, timeout=10)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        print(f"{RED}❌ Network error — check your connection.{RESET}")
        return None
    except requests.exceptions.Timeout:
        print(f"{YELLOW}⚠️  Request timed out, will retry...{RESET}")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"{RED}❌ HTTP error: {e}{RESET}")
        return None

def print_ticker(data: dict, btc_alert: float):
    """Print the price ticker table."""
    # Clear screen for a live-dashboard feel
    os.system("clear" if os.name == "posix" else "cls")

    timestamp = time.strftime("%H:%M:%S")
    print(f"{BOLD}{'─' * 52}{RESET}")
    print(f"{BOLD}  💹 CRYPTO WATCHER          {timestamp}{RESET}")
    print(f"{BOLD}{'─' * 52}{RESET}")
    print(f"  {'COIN':<12} {'PRICE (USD)':>14}  {'24H CHANGE':>12}  TREND")
    print(f"  {'─' * 48}")

    for coin_id, coin_data in data.items():
        name, ticker, symbol = COIN_NAMES.get(coin_id, (coin_id, "???", "?"))
        price  = coin_data.get("usd", 0)
        change = coin_data.get("usd_24h_change", 0) or 0

        trend_emoji = "📈" if change >= 0 else "📉"
        color = GREEN if change >= 0 else RED
        change_str = f"{change:+.2f}%"

        price_str = f"${price:,.2f}" if price >= 1 else f"${price:.6f}"
        print(f"  {symbol} {name:<10} {price_str:>14}  {color}{change_str:>12}{RESET}  {trend_emoji}")

    print(f"  {'─' * 48}")

    # BTC alert
    btc_price = data.get("bitcoin", {}).get("usd", 0)
    if btc_price and btc_price < btc_alert:
        print(f"\n  {RED}{BOLD}🚨 BTC ALERT: ${btc_price:,.0f} is BELOW your target of ${btc_alert:,.0f}!{RESET}")
    else:
        print(f"\n  BTC alert threshold: ${btc_alert:,.0f}  {'✅ Not triggered' if btc_price else ''}")

    print(f"\n  {YELLOW}Press Ctrl+C to exit | Refreshes every 30s{RESET}")
    print(f"{'─' * 52}")

# --- Main ---
print(f"{BOLD}💹 CRYPTO WATCHER{RESET}")

try:
    btc_alert = float(input("Set BTC price alert threshold (e.g. 50000): $") or "50000")
except ValueError:
    btc_alert = 50000.0

print(f"\nWatching BTC/ETH/DOGE... Alert if BTC < ${btc_alert:,.0f}")
print("Press Ctrl+C at any time to stop.\n")

try:
    while True:
        data = fetch_prices()
        if data:
            print_ticker(data, btc_alert)
        time.sleep(30)
except KeyboardInterrupt:
    print(f"\n\n{GREEN}✅ Crypto Watcher stopped. Goodbye!{RESET}")
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ ANSI escape codes — color and bold formatting in the terminal
# ✅ time.sleep() + while True — building a polling/live-update loop
# ✅ KeyboardInterrupt — catching Ctrl+C for a clean exit message
# ✅ os.system("clear") — refreshing the terminal for a dashboard effect
#
# 🔗 BUILDS ON: Exercise 183 (API fetching, error handling, formatting)
# 🚀 NEXT: Exercise 185 — The GitHub Scanner
