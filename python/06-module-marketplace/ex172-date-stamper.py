# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 172: The Date Stamper
# MODULE: Module Marketplace | TOPIC: datetime module
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You're building the event logging system for TechConf 2025.
# Every event needs a proper timestamp. Speakers need to know how many days
# until the conference starts. Attendees want dates formatted for their region.
# And the badge printer needs each person's exact age verified on the day.
# Dates are everywhere in software — master them here.
#
# 🎯 YOUR MISSION:
# 1) datetime.now() — get current date and time
# 2) Format dates: "Monday, January 15, 2024" and "15/01/2024" and ISO format
# 3) Calculate days between two dates (e.g., today → conference date)
# 4) Add 30 days to today (early bird deadline)
# 5) Find what day of the week a given date falls on
# 6) Age calculator: given a birthdate, compute exact age in years
#
# 💡 HINT: strftime() formats a datetime; strptime() PARSES a string into a datetime.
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
from datetime import datetime, date, timedelta

print("═" * 55)
print("  📅  TECHCONF 2025 — Date Stamper")
print("═" * 55)

# ── STEP 1: Current date and time ─────────────────────────────────────────────
now   = datetime.now()          # datetime object: date + time
today = date.today()            # date-only object

print(f"\n  Current datetime : {now}")
print(f"  Current date     : {today}")
print(f"  Type of now      : {type(now).__name__}")
print(f"  Type of today    : {type(today).__name__}")

# ── STEP 2: Format dates multiple ways ────────────────────────────────────────
# strftime() — "string format time" — datetime → string
verbose_fmt  = now.strftime("%A, %B %d, %Y")        # "Monday, January 15, 2024"
eu_fmt       = now.strftime("%d/%m/%Y")             # "15/01/2024"
us_fmt       = now.strftime("%m/%d/%Y")             # "01/15/2024"
iso_fmt      = now.strftime("%Y-%m-%dT%H:%M:%S")   # ISO 8601 format
time_only    = now.strftime("%I:%M %p")             # "02:30 PM"

print(f"\n  📆  DATE FORMATS:")
print(f"  Verbose   : {verbose_fmt}")
print(f"  European  : {eu_fmt}")
print(f"  American  : {us_fmt}")
print(f"  ISO 8601  : {iso_fmt}")
print(f"  Time only : {time_only}")

# strptime() — parse a string into a datetime object
date_string = "2025-09-15 09:00:00"
parsed_dt   = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
print(f"\n  Parsed '{date_string}' → {type(parsed_dt).__name__}: {parsed_dt}")

# ── STEP 3: Days between two dates ────────────────────────────────────────────
conference_date = date(2025, 9, 15)
delta           = conference_date - today    # timedelta object

print(f"\n  ⏳  COUNTDOWN TO TECHCONF 2025:")
print(f"  Conference date : {conference_date.strftime('%A, %B %d, %Y')}")
print(f"  Today           : {today.strftime('%A, %B %d, %Y')}")

if delta.days > 0:
    weeks, extra_days = divmod(delta.days, 7)
    print(f"  Days remaining  : {delta.days} days ({weeks} weeks, {extra_days} days)")
elif delta.days == 0:
    print(f"  🎉 The conference is TODAY!")
else:
    print(f"  📺 Conference was {abs(delta.days)} days ago.")

# ── STEP 4: Add 30 days (early bird deadline) ─────────────────────────────────
early_bird = today + timedelta(days=30)
print(f"\n  🐦  Early bird deadline: {early_bird.strftime('%A, %B %d, %Y')}")
print(f"  (today + 30 days)")

# timedelta can also add hours, minutes, seconds
in_two_hours = now + timedelta(hours=2, minutes=30)
print(f"  In 2h 30min     : {in_two_hours.strftime('%H:%M on %B %d')}")

# ── STEP 5: Day of the week for any date ──────────────────────────────────────
target_date = date(2000, 1, 1)   # The famous Y2K date
day_name    = target_date.strftime("%A")   # Full day name
day_num     = target_date.weekday()        # 0=Monday … 6=Sunday

days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

print(f"\n  📆  DAY FINDER:")
print(f"  {target_date} was a {day_name} (weekday()={day_num})")
print(f"  Days of week index: {days_of_week}")

# ── STEP 6: Age calculator ─────────────────────────────────────────────────────
def calculate_age(birthdate_str):
    """Calculate exact age in years from a birthdate string 'YYYY-MM-DD'."""
    birth = date.fromisoformat(birthdate_str)
    today_local = date.today()

    # Subtract years carefully — check if birthday has passed this year
    age = today_local.year - birth.year

    # If today is before this year's birthday, subtract 1
    had_birthday_this_year = (today_local.month, today_local.day) >= (birth.month, birth.day)
    if not had_birthday_this_year:
        age -= 1

    next_birthday_year = today_local.year + (0 if had_birthday_this_year else 1)
    # Edge case for Feb 29 birthdays — use Feb 28 in non-leap years
    try:
        next_birthday = birth.replace(year=next_birthday_year)
    except ValueError:
        next_birthday = birth.replace(year=next_birthday_year, day=28)

    days_until_next = (next_birthday - today_local).days
    return age, days_until_next

print(f"\n  🎂  AGE CALCULATOR:")
test_birthdates = ["1990-06-15", "2000-01-01", "1985-12-31"]
for bd in test_birthdates:
    age, days_until = calculate_age(bd)
    print(f"  Born {bd} → Age: {age} years old | Next birthday in: {days_until} days")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ strftime() — datetime → formatted string with % codes (%Y=year, %m=month, etc.)
# ✅ strptime() — parses string → datetime; you must provide the matching format
# ✅ timedelta — represents a duration; add/subtract to dates for deadline math
# ✅ date.fromisoformat() — the easiest way to parse "YYYY-MM-DD" format strings
# ✅ weekday() — returns 0–6 (Mon–Sun); isoweekday() returns 1–7 (Mon–Sun)

# 🔗 BUILDS ON: Exercise 171 — random module (standard library patterns)
# 🚀 NEXT: Exercise 173 — The Math Wizard
