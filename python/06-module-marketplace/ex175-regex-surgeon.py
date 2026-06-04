# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 175: The Regex Surgeon
# MODULE: Module Marketplace | TOPIC: re module, Patterns, Validation
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your data cleaning pipeline receives messy user records — emails
# buried in paragraphs, phone numbers in six different formats, dates
# written every which way. Regex is your surgical extraction tool:
# precise, fast, and reusable across millions of records.
#
# 🎯 YOUR MISSION:
# 1) Messy paragraph containing embedded emails, phones, and dates
# 2) re.findall() to extract all email addresses
# 3) Extract phone numbers in multiple formats (+1-555-123-4567, (555)123-4567, 555.123.4567)
# 4) re.match() / re.fullmatch() to validate emails, URLs, and dates
# 5) re.sub() to replace all digits with "#" for anonymisation
# 6) re.split() on multiple delimiters
#
# 💡 HINT: Use raw strings r"..." for patterns so backslashes are literal.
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
import re

# ── 1: Messy source text ─────────────────────────────
messy = """
Contact alice.smith@example.com for billing or reach bob_99@corp.io about the project.
Call us: +1-415-555-0192 (main), (212)555-0847 (NY office), or 303.555.0712 (Denver).
Report dated 2024-01-15 submitted; follow-up on 03/22/2024 and again on 15-Jun-2024.
Invalid addresses: not-an-email, @nodomain.com, missing@
More phones: 718-555-0256, +44-20-7946-0958 (London), 555.123.4567
Visit https://www.example.com/path?q=1 or http://api.mysite.org for documentation.
"""


# ── 2: Extract email addresses ───────────────────────
EMAIL_PATTERN = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
emails = re.findall(EMAIL_PATTERN, messy)
print("=== Extracted Emails ===")
for email in emails:
    print(f"  {email}")


# ── 3: Extract phone numbers (multiple formats) ───────
# Matches: +1-555-123-4567 | (555)123-4567 | 555.123.4567 | 718-555-0256
PHONE_PATTERN = r"""
    (?:\+\d{1,3}[-.\s])?        # optional country code +X
    (?:\(\d{3}\)|\d{3})         # area code: (555) or 555
    [-.\s]?                      # separator
    \d{3}                        # exchange
    [-.\s]?                      # separator
    \d{4}                        # subscriber
"""
phones = re.findall(PHONE_PATTERN, messy, re.VERBOSE)
print("\n=== Extracted Phone Numbers ===")
for phone in phones:
    print(f"  '{phone.strip()}'")


# ── 4: Validation with fullmatch ─────────────────────
def validate(pattern, test_cases, label):
    print(f"\n=== Validate: {label} ===")
    for value in test_cases:
        match = re.fullmatch(pattern, value)
        status = "✓ VALID  " if match else "✗ invalid"
        print(f"  {status}: {value}")

EMAIL_STRICT = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
validate(EMAIL_STRICT,
         ["user@example.com", "bad@", "no-at-sign", "a.b+c@x.io"],
         "Email")

URL_PATTERN = r"https?://[a-zA-Z0-9.\-]+(:\d+)?(/[^\s]*)?"
validate(URL_PATTERN,
         ["https://www.example.com", "http://api.site.org/v2", "ftp://bad.com", "notaurl"],
         "URL")

DATE_ISO = r"\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])"
validate(DATE_ISO,
         ["2024-01-15", "2024-13-01", "2024-00-10", "1999-12-31"],
         "ISO Date (YYYY-MM-DD)")


# ── 5: Anonymise — replace digits with "#" ────────────
anonymised = re.sub(r"\d", "#", messy)
print("\n=== Anonymised (digits → #) ===")
# Show just the first 3 lines for brevity
for line in anonymised.strip().splitlines()[:3]:
    if line.strip():
        print(f"  {line.strip()}")


# ── 6: re.split on multiple delimiters ───────────────
csv_like = "Alice;Bob,Charlie | Dave::Eve / Frank"
parts = re.split(r"[;,|:/\s]+", csv_like.strip())
print(f"\n=== re.split on multiple delimiters ===")
print(f"  Input : '{csv_like}'")
print(f"  Output: {parts}")


# ── Bonus: Named groups ───────────────────────────────
LOG_LINE = "2024-06-03 14:23:07 ERROR app.py:142 Connection refused"
LOG_PATTERN = r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) (?P<level>\w+) (?P<file>\S+) (?P<msg>.+)"
m = re.match(LOG_PATTERN, LOG_LINE)
if m:
    print("\n=== Named Groups from Log Line ===")
    for key, val in m.groupdict().items():
        print(f"  {key:<6}: {val}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ re.findall — returns a list of all non-overlapping matches
# ✅ re.fullmatch — the entire string must match (stricter than re.match)
# ✅ re.sub — search-and-replace with a pattern; use \g<name> for groups
# ✅ re.VERBOSE — allows whitespace and comments inside patterns for readability
# ✅ named groups (?P<name>...) — access captured substrings by name
#
# 🔗 BUILDS ON: Exercise 174 — os module (file paths often need regex cleaning)
# 🚀 NEXT: Exercise 176 — The Color Terminal
