# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 185: The GitHub Scanner
# MODULE: Web Lab | TOPIC: requests, Pagination, Analysis
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your open-source due-diligence tool audits any GitHub user's public
# activity. Before partnering with a developer, you want to know: what
# do they build, how popular is it, are their repos maintained, and what
# language do they favor? One API call tells you everything.
#
# 🎯 YOUR MISSION:
# 1) Fetch: https://api.github.com/users/{username}/repos?per_page=100
# 2) List each repo: name, stars, language, updated_at
# 3) Sort repos by stars descending — show the top 5
# 4) Find the most popular language (count repos per language)
# 5) Find stale repos: not updated in more than 365 days
# 6) Print a summary: total repos, total stars, top lang, stale count
#
# 💡 HINT: updated_at is an ISO 8601 string. Use datetime.fromisoformat()
#          to parse it, then compare with datetime.now(timezone.utc).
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
from datetime import datetime, timezone, timedelta
from collections import Counter

GITHUB_API = "https://api.github.com"
STALE_DAYS = 365

def fetch_repos(username: str) -> list | None:
    """Fetch all public repos for a GitHub user (up to 100)."""
    url = f"{GITHUB_API}/users/{username}/repos"
    params = {"per_page": 100, "sort": "updated", "direction": "desc"}
    headers = {"Accept": "application/vnd.github+json"}
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        if r.status_code == 404:
            print(f"❌ User '{username}' not found on GitHub.")
            return None
        if r.status_code == 403:
            print("❌ Rate limited. Wait a minute and try again.")
            return None
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        print("❌ Network error — check your internet connection.")
        return None
    except requests.exceptions.Timeout:
        print("❌ GitHub API timed out.")
        return None

def parse_date(iso_str: str) -> datetime:
    """Parse GitHub's ISO 8601 date string to a timezone-aware datetime."""
    return datetime.fromisoformat(iso_str.replace("Z", "+00:00"))

def analyze_repos(repos: list) -> dict:
    """Return a dict of analysis results."""
    now = datetime.now(timezone.utc)
    stale_cutoff = now - timedelta(days=STALE_DAYS)

    languages = Counter()
    stale = []
    total_stars = 0

    for repo in repos:
        lang    = repo.get("language") or "Unknown"
        stars   = repo.get("stargazers_count", 0)
        updated = parse_date(repo["updated_at"])

        languages[lang] += 1
        total_stars += stars
        if updated < stale_cutoff:
            stale.append(repo)

    top_lang = languages.most_common(1)[0] if languages else ("N/A", 0)

    return {
        "total_stars": total_stars,
        "languages": languages,
        "top_language": top_lang,
        "stale": stale,
    }

def print_report(username: str, repos: list, analysis: dict):
    """Print a formatted GitHub scanner report."""
    print(f"\n{'═' * 56}")
    print(f"  🔍 GITHUB SCANNER — @{username}")
    print(f"{'═' * 56}")

    # Top 5 repos by stars
    sorted_repos = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)
    print(f"\n⭐ TOP 5 REPOS BY STARS:")
    print(f"  {'REPO':<35} {'STARS':>6}  LANGUAGE")
    print(f"  {'─' * 52}")
    for repo in sorted_repos[:5]:
        lang = repo.get("language") or "—"
        name = repo["name"][:34]
        print(f"  {name:<35} {repo['stargazers_count']:>6}  {lang}")

    # Language breakdown
    print(f"\n🗣️  LANGUAGE BREAKDOWN:")
    for lang, count in analysis["languages"].most_common(5):
        bar = "█" * count
        print(f"  {lang:<15} {count:>3} repos  {bar}")

    # Stale repos
    stale = analysis["stale"]
    print(f"\n🕸️  STALE REPOS (not updated in {STALE_DAYS}+ days): {len(stale)}")
    for repo in stale[:5]:
        updated = parse_date(repo["updated_at"]).strftime("%Y-%m-%d")
        print(f"  • {repo['name']:<35} last updated: {updated}")
    if len(stale) > 5:
        print(f"  ... and {len(stale) - 5} more")

    # Summary
    top_lang, top_count = analysis["top_language"]
    print(f"\n📊 SUMMARY")
    print(f"  Total public repos : {len(repos)}")
    print(f"  Total stars earned : {analysis['total_stars']:,}")
    print(f"  Dominant language  : {top_lang} ({top_count} repos)")
    print(f"  Stale repos        : {len(stale)}/{len(repos)}")
    print(f"{'═' * 56}\n")

# --- Main ---
print("🔭 GITHUB SCANNER")
username = input("Enter GitHub username (e.g. torvalds, gvanrossum): ").strip()
if not username:
    username = "torvalds"

print(f"\n📡 Fetching repos for @{username}...")
repos = fetch_repos(username)

if repos:
    print(f"✅ Found {len(repos)} public repos")
    analysis = analyze_repos(repos)
    print_report(username, repos, analysis)
# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ GitHub REST API — no auth needed for public data (60 req/hr unauthenticated)
# ✅ collections.Counter — elegant frequency counting for language analysis
# ✅ datetime with timezone — parsing ISO 8601 dates and comparing with now()
# ✅ Sorting dicts/lists — sorted() with a key lambda and reverse=True
#
# 🔗 BUILDS ON: Exercise 182 (JSON parsing), Exercise 181 (headers, status codes)
# 🚀 NEXT: Exercise 186 — The POST Agent
