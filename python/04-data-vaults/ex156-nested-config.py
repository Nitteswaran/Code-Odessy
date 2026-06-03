# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 156: The Nested Config
# MODULE: Data Vaults | TOPIC: Nested Dicts, Safe Access, Recursive Update
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your app has a deeply nested configuration file loaded as a dict.
# Missing keys crash the program. Naive updates wipe sibling settings.
# Today you'll write safe_get for any-depth access and deep_update
# that merges configs without ever destroying existing values.
#
# 🎯 YOUR MISSION:
# 1) config dict: 4 levels deep (app → database → connection → timeout)
# 2) Safe get: config.get("db", {}).get("host", "localhost") chaining pattern
# 3) Write safe_get(config, *keys, default=None) — handles any depth
# 4) Write deep_update(base, override) — merges without overwriting siblings
# 5) Test: update just the timeout without losing other db settings
#
# 💡 HINT: deep_update is recursive — if both values are dicts, recurse; else overwrite.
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
import json
import copy

# ── 1: Deeply nested config ──────────────────────────
config = {
    "app": {
        "name": "DataVault",
        "version": "2.4.1",
        "debug": False,
        "logging": {
            "level": "INFO",
            "format": "%(asctime)s — %(levelname)s — %(message)s",
            "file": "/var/log/datavault.log",
        },
    },
    "database": {
        "engine": "postgresql",
        "name": "vaultdb",
        "connection": {
            "host": "db.internal",
            "port": 5432,
            "timeout": 30,
            "pool_size": 10,
            "ssl": True,
        },
        "credentials": {
            "user": "vault_app",
            "password": "s3cr3t!",
        },
    },
    "cache": {
        "backend": "redis",
        "host": "cache.internal",
        "port": 6379,
        "ttl": 3600,
    },
}


# ── 2: Chained .get() pattern ────────────────────────
print("=== Safe Chained .get() ===")
host    = config.get("database", {}).get("connection", {}).get("host", "localhost")
timeout = config.get("database", {}).get("connection", {}).get("timeout", 5)
missing = config.get("smtp", {}).get("host", "NO SMTP CONFIGURED")

print(f"  db.connection.host    : {host}")
print(f"  db.connection.timeout : {timeout}")
print(f"  smtp.host (missing)   : {missing}")


# ── 3: safe_get — arbitrary depth ────────────────────
def safe_get(cfg, *keys, default=None):
    """
    Navigate a nested dict with a sequence of keys.
    Returns default if any key is missing or if a value is not a dict.
    """
    current = cfg
    for key in keys:
        if not isinstance(current, dict):
            return default
        current = current.get(key, None)
        if current is None:
            return default
    return current

print("\n=== safe_get ===")
print(safe_get(config, "database", "connection", "host"))          # db.internal
print(safe_get(config, "database", "connection", "timeout"))       # 30
print(safe_get(config, "database", "connection", "retry_limit"))   # None
print(safe_get(config, "smtp", "port", default=587))               # 587 (default)
print(safe_get(config, "app", "logging", "level"))                 # INFO
print(safe_get(config, "cache", "ttl"))                            # 3600


# ── 4: deep_update — recursive merge ─────────────────
def deep_update(base, override):
    """
    Recursively merge override into a copy of base.
    Dict values are merged; any other type is overwritten.
    The original base dict is NOT modified.
    """
    result = copy.deepcopy(base)
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_update(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


# ── 5: Test — update timeout without losing siblings ─
print("\n=== deep_update test ===")
print(f"Before — pool_size : {safe_get(config, 'database', 'connection', 'pool_size')}")
print(f"Before — timeout   : {safe_get(config, 'database', 'connection', 'timeout')}")
print(f"Before — ssl       : {safe_get(config, 'database', 'connection', 'ssl')}")

override = {
    "database": {
        "connection": {
            "timeout": 60,   # ← only change this
        }
    }
}

updated = deep_update(config, override)

print(f"\nAfter  — pool_size : {safe_get(updated, 'database', 'connection', 'pool_size')}")  # unchanged
print(f"After  — timeout   : {safe_get(updated, 'database', 'connection', 'timeout')}")     # 60
print(f"After  — ssl       : {safe_get(updated, 'database', 'connection', 'ssl')}")         # unchanged

# Confirm original config is untouched
print(f"\nOriginal still 30? {config['database']['connection']['timeout'] == 30}  ✓")


# ── Bonus: pretty-print config ────────────────────────
def print_config(cfg, indent=0):
    """Simple recursive pretty-printer for nested dicts."""
    for key, value in cfg.items():
        if isinstance(value, dict):
            print("  " * indent + f"{key}:")
            print_config(value, indent + 1)
        else:
            print("  " * indent + f"{key}: {value!r}")

print("\n=== Updated Config (relevant section) ===")
print_config(updated["database"])

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ chained .get() — safe multi-level access without KeyError, with defaults
# ✅ safe_get — generalises the pattern to any depth using *args
# ✅ deep_update — recursive merge that respects nested structure
# ✅ copy.deepcopy — ensures mutations to the result never affect the original
#
# 🔗 BUILDS ON: Exercise 155 — Stack/Queue (data structure design patterns)
# 🚀 NEXT: Exercise 157 — The Comprehension Lab
