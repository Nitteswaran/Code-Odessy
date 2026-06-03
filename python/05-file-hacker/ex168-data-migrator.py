# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 168: The Data Migrator
# MODULE: File Hacker | TOPIC: JSON Transform, File I/O Pipeline
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your company just acquired a startup and inherited their messy database.
# Their user records use inconsistent field names and are missing key computed fields.
# Before you can import them into your shiny new system, you must transform
# every single record. This is called data migration — and it's a daily reality in tech.
#
# 🎯 YOUR MISSION:
# 1) Write old_data.json with 5 user records in the old format:
#    {user_id, full_name, email_address, join_date}
# 2) Transform each record to new format:
#    {id, firstName, lastName, email, joinDate, accountAge_days, username}
# 3) Write the result to new_data.json
# 4) Verify by reading new_data.json back and printing each transformed record
#
# 💡 HINT: Use datetime.date.fromisoformat("2021-03-15") to parse date strings.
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
import json
import datetime

OLD_FILE = "old_data.json"
NEW_FILE = "new_data.json"

# ── STEP 1: Write old_data.json (the legacy format) ────────────────────────────
old_records = [
    {
        "user_id": 1001,
        "full_name": "Alice Johnson",
        "email_address": "alice.johnson@example.com",
        "join_date": "2021-03-15"
    },
    {
        "user_id": 1002,
        "full_name": "Bob Martinez",
        "email_address": "bob.m@example.com",
        "join_date": "2020-11-02"
    },
    {
        "user_id": 1003,
        "full_name": "Carol Anne Chen",
        "email_address": "carol.chen@startup.io",
        "join_date": "2022-07-19"
    },
    {
        "user_id": 1004,
        "full_name": "David Kim",
        "email_address": "dkim@example.com",
        "join_date": "2019-05-30"
    },
    {
        "user_id": 1005,
        "full_name": "Emma Wilson",
        "email_address": "emma.w@example.com",
        "join_date": "2023-01-08"
    }
]

with open(OLD_FILE, "w") as f:
    json.dump(old_records, f, indent=2)

print(f"✅ {OLD_FILE} written — {len(old_records)} legacy records")

# ── STEP 2: Transform each record ─────────────────────────────────────────────
def generate_username(email):
    """Generate username from email prefix — lowercase, no dots."""
    prefix = email.split("@")[0]        # "alice.johnson"
    return prefix.replace(".", "_")     # "alice_johnson"

def split_name(full_name):
    """Split 'First [Middle] Last' into first and last."""
    parts = full_name.strip().split()
    first = parts[0]
    last  = parts[-1]                   # Last word is the surname
    return first, last

def compute_account_age(join_date_str):
    """Calculate how many days since the user joined."""
    join_date = datetime.date.fromisoformat(join_date_str)
    today     = datetime.date.today()
    return (today - join_date).days

def transform_record(old):
    """Transform one old-format record to new format."""
    first, last = split_name(old["full_name"])
    age_days    = compute_account_age(old["join_date"])

    return {
        "id":              old["user_id"],
        "firstName":       first,
        "lastName":        last,
        "email":           old["email_address"],
        "joinDate":        old["join_date"],
        "accountAge_days": age_days,
        "username":        generate_username(old["email_address"])
    }

# Read old data and transform all records
with open(OLD_FILE, "r") as f:
    old_data = json.load(f)

new_records = [transform_record(record) for record in old_data]

print(f"🔄 Transformed {len(new_records)} records")

# ── STEP 3: Write new_data.json ────────────────────────────────────────────────
with open(NEW_FILE, "w") as f:
    json.dump(new_records, f, indent=2)

print(f"✅ {NEW_FILE} written\n")

# ── STEP 4: Verify by reading back ────────────────────────────────────────────
with open(NEW_FILE, "r") as f:
    verified = json.load(f)

print("═" * 60)
print("  MIGRATION VERIFICATION REPORT")
print("═" * 60)

for record in verified:
    print(f"\n  User: {record['firstName']} {record['lastName']}")
    print(f"    id           : {record['id']}")
    print(f"    username     : @{record['username']}")
    print(f"    email        : {record['email']}")
    print(f"    joinDate     : {record['joinDate']}")
    print(f"    accountAge   : {record['accountAge_days']:,} days "
          f"({record['accountAge_days'] // 365} years, "
          f"{(record['accountAge_days'] % 365) // 30} months)")

print("\n" + "═" * 60)
print(f"  ✅ Migration complete: {len(old_data)} → {len(verified)} records")

# Show a side-by-side diff for one record
print(f"\n📊 BEFORE vs AFTER (record 1):")
print(f"\n  OLD: {json.dumps(old_data[0], indent=2)}")
print(f"\n  NEW: {json.dumps(verified[0], indent=2)}")
# ═══════════════════════════════════════════════════════

# 📝 WHAT YOU LEARNED:
# ✅ Data transformation pipeline — read → process → write is the foundation of ETL
# ✅ datetime.date.fromisoformat() — parses "YYYY-MM-DD" string into a date object
# ✅ timedelta arithmetic — subtracting two dates gives a timedelta with .days
# ✅ List comprehension with function — [transform(r) for r in records] is elegant ETL
# ✅ Field renaming — old["email_address"] → new["email"] is a common migration task

# 🔗 BUILDS ON: Exercise 163 — JSON Vault (json module read/write)
# 🚀 NEXT: Exercise 169 — The Backup Creator
