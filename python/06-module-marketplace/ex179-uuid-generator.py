# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 179: The UUID Generator
# MODULE: Module Marketplace | TOPIC: uuid module
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your distributed database needs unique IDs that won't collide even
# when 100 servers insert records simultaneously. UUIDs solve this
# mathematically — a random UUID4 has a collision probability so small
# it's effectively impossible, and it needs no central coordinator.
#
# 🎯 YOUR MISSION:
# 1) uuid.uuid4(): random UUID — generate 5 and show they're all different
# 2) uuid.uuid1(): time-based UUID (node + timestamp)
# 3) uuid.uuid5(NAMESPACE_URL, name): deterministic UUID — same input, same UUID
# 4) Build record_id(record_type): prefix + uuid4, e.g. "USR-<uuid>"
# 5) Validate UUID format with a regex
# 6) uuid.UUID(str): parse a UUID string back to an object
#
# 💡 HINT: str(uuid.uuid4()) returns "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx" format.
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
import uuid
import re
import time


# ── 1: uuid4() — random UUIDs ────────────────────────
print("=== 1: uuid4() — Random UUIDs ===")
uuid4s = [uuid.uuid4() for _ in range(5)]
for i, u in enumerate(uuid4s, 1):
    print(f"  [{i}] {u}")

# Prove they're all unique
assert len(set(str(u) for u in uuid4s)) == 5
print("  All 5 are unique ✓")


# ── 2: uuid1() — time + MAC address ─────────────────
print("\n=== 2: uuid1() — Time-Based UUID ===")
u1a = uuid.uuid1()
time.sleep(0.001)
u1b = uuid.uuid1()

print(f"  uuid1 first : {u1a}")
print(f"  uuid1 second: {u1b}")
print(f"  Different?  : {u1a != u1b}")

# uuid1 encodes a timestamp; we can decode it
timestamp_100ns = u1a.time           # 100-nanosecond intervals since 1582-10-15
# Convert to unix timestamp (seconds)
unix_ts = (timestamp_100ns - 0x01b21dd213814000) / 1e7
print(f"  Encoded unix timestamp ≈ {unix_ts:.2f}")


# ── 3: uuid5() — deterministic / namespace UUIDs ────
print("\n=== 3: uuid5() — Deterministic UUID ===")
# Same namespace + same name → same UUID every time
name = "https://example.com/users/alice"

u5_first  = uuid.uuid5(uuid.NAMESPACE_URL, name)
u5_second = uuid.uuid5(uuid.NAMESPACE_URL, name)
u5_other  = uuid.uuid5(uuid.NAMESPACE_URL, "https://example.com/users/bob")

print(f"  Alice (1st call): {u5_first}")
print(f"  Alice (2nd call): {u5_second}")
print(f"  Bob  (different): {u5_other}")
print(f"  Deterministic?  : {u5_first == u5_second} ✓")
print(f"  Alice ≠ Bob?    : {u5_first != u5_other} ✓")

# Available namespaces
print(f"\n  NAMESPACE_URL  : {uuid.NAMESPACE_URL}")
print(f"  NAMESPACE_DNS  : {uuid.NAMESPACE_DNS}")
print(f"  NAMESPACE_OID  : {uuid.NAMESPACE_OID}")
print(f"  NAMESPACE_X500 : {uuid.NAMESPACE_X500}")


# ── 4: record_id() factory ───────────────────────────
print("\n=== 4: record_id() Factory ===")
PREFIXES = {
    "user":        "USR",
    "transaction": "TXN",
    "session":     "SES",
    "order":       "ORD",
    "product":     "PRD",
}

def record_id(record_type):
    """Generate a prefixed UUID for a given record type."""
    prefix = PREFIXES.get(record_type.lower(), record_type.upper()[:3])
    return f"{prefix}-{uuid.uuid4()}"

for rtype in ["user", "transaction", "session", "order", "unknown"]:
    print(f"  {rtype:<12}: {record_id(rtype)}")


# ── 5: Validate UUID format with regex ───────────────
print("\n=== 5: UUID Validation ===")
UUID_PATTERN = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$",
    re.IGNORECASE,
)

def is_valid_uuid(s):
    return bool(UUID_PATTERN.match(s))

test_strings = [
    str(uuid.uuid4()),                          # valid v4
    str(uuid.uuid1()),                          # valid v1
    "not-a-uuid",                               # invalid
    "12345678-1234-1234-1234-123456789012",     # wrong version digit
    "550e8400-e29b-41d4-a716-446655440000",     # classic example — valid
    "XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX",    # invalid chars
]

for s in test_strings:
    status = "✓ valid  " if is_valid_uuid(s) else "✗ invalid"
    print(f"  {status}: {s}")


# ── 6: Parse UUID string back to UUID object ─────────
print("\n=== 6: Parse UUID from String ===")
raw_str = "550e8400-e29b-41d4-a716-446655440000"
parsed  = uuid.UUID(raw_str)

print(f"  String  : {raw_str}")
print(f"  UUID obj: {parsed}")
print(f"  Version : {parsed.version}")
print(f"  Variant : {parsed.variant}")
print(f"  int form: {parsed.int}")
print(f"  hex form: {parsed.hex}")
print(f"  bytes   : {parsed.bytes.hex()}")

# Round-trip proof
assert str(parsed) == raw_str
print(f"  str(parsed) == original? ✓")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ uuid4() — cryptographically random; effectively zero collision probability
# ✅ uuid1() — time + MAC address; sortable by creation time but leaks machine info
# ✅ uuid5() — SHA-1 hash of (namespace, name); deterministic and reproducible
# ✅ uuid.UUID() — parse a string back to a UUID object with rich attributes
# ✅ version bit — the 3rd group's first digit (4 = random, 1 = time-based, etc.)
#
# 🔗 BUILDS ON: Exercise 178 — External modules; Exercise 175 — regex validation
# 🚀 NEXT: Exercise 180 — The Scheduled Task
