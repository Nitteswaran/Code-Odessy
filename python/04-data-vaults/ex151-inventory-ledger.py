# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 151: The Inventory Ledger
# MODULE: Data Vaults | TOPIC: Dictionaries, CRUD
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# You manage a warehouse database for a supply-chain company.
# The entire inventory lives in a Python dict where SKU codes
# are the keys and product details are nested dicts as values.
# Build the full CRUD suite so the warehouse can run smoothly.
#
# 🎯 YOUR MISSION:
# 1) inventory dict with 5 items: {"SKU001": {"name": ..., "qty": ..., "price": ...}, ...}
# 2) add_item(sku, name, qty, price)
# 3) remove_item(sku) — raises KeyError if not found
# 4) update_stock(sku, change) — prevents negative stock
# 5) find_low_stock(threshold) → list of SKUs
# 6) total_value() → sum(qty * price for all items)
# 7) print_report() — formatted table
#
# 💡 HINT: Use inventory[sku] = {...} to add, del inventory[sku] to remove.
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

# ── 1: Initial inventory ─────────────────────────────
inventory = {
    "SKU001": {"name": "Widget A",      "qty": 100, "price":  9.99},
    "SKU002": {"name": "Gadget Pro",    "qty":  45, "price": 49.99},
    "SKU003": {"name": "Bolt Pack 50",  "qty": 500, "price":  2.49},
    "SKU004": {"name": "Power Cable",   "qty":   8, "price": 14.99},
    "SKU005": {"name": "USB Hub 7-port","qty":  23, "price": 29.99},
}


# ── 2: Add item ───────────────────────────────────────
def add_item(sku, name, qty, price):
    if sku in inventory:
        raise ValueError(f"{sku} already exists — use update_stock() to change quantity.")
    if qty < 0 or price < 0:
        raise ValueError("Quantity and price must be non-negative.")
    inventory[sku] = {"name": name, "qty": qty, "price": price}
    print(f"Added: {sku} — {name}")


# ── 3: Remove item ────────────────────────────────────
def remove_item(sku):
    if sku not in inventory:
        raise KeyError(f"SKU '{sku}' not found in inventory.")
    removed = inventory.pop(sku)
    print(f"Removed: {sku} — {removed['name']}")


# ── 4: Update stock (prevents negative) ──────────────
def update_stock(sku, change):
    """change can be positive (restock) or negative (shipment)."""
    if sku not in inventory:
        raise KeyError(f"SKU '{sku}' not found.")
    new_qty = inventory[sku]["qty"] + change
    if new_qty < 0:
        raise ValueError(
            f"Cannot reduce {sku} by {abs(change)} — only {inventory[sku]['qty']} in stock."
        )
    inventory[sku]["qty"] = new_qty
    print(f"Updated {sku}: qty now {new_qty}")


# ── 5: Find low-stock SKUs ────────────────────────────
def find_low_stock(threshold=20):
    return [sku for sku, data in inventory.items() if data["qty"] <= threshold]


# ── 6: Total inventory value ──────────────────────────
def total_value():
    return sum(d["qty"] * d["price"] for d in inventory.values())


# ── 7: Formatted report ───────────────────────────────
def print_report():
    header = f"{'SKU':<8} {'Name':<20} {'Qty':>6} {'Price':>8} {'Value':>10}"
    divider = "-" * len(header)
    print("\n" + divider)
    print(f"{'WAREHOUSE INVENTORY REPORT':^{len(header)}}")
    print(divider)
    print(header)
    print(divider)
    for sku, d in sorted(inventory.items()):
        value = d["qty"] * d["price"]
        flag = " ⚠" if d["qty"] <= 20 else ""
        print(f"{sku:<8} {d['name']:<20} {d['qty']:>6} {d['price']:>8.2f} {value:>10.2f}{flag}")
    print(divider)
    print(f"{'TOTAL VALUE':>{len(header) - 12}} {total_value():>10.2f}")
    print(divider)


# ── Demo ──────────────────────────────────────────────
print_report()

add_item("SKU006", "HDMI Cable 2m", 60, 11.99)
update_stock("SKU004", -3)      # ship 3 cables
update_stock("SKU001", 50)      # restock 50 widgets

print(f"\nLow stock (≤20 units): {find_low_stock(20)}")
print(f"Total inventory value: ${total_value():,.2f}")

try:
    update_stock("SKU004", -10)  # only 5 left — should raise
except ValueError as e:
    print(f"\nCaught error: {e}")

remove_item("SKU006")
print_report()

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ nested dict — values can themselves be dicts, enabling record-style storage
# ✅ dict CRUD — add with assignment, remove with pop/del, update by key access
# ✅ guard clauses — check preconditions and raise descriptive errors early
# ✅ dict comprehension / iteration — .items() gives (key, value) pairs for loops
#
# 🔗 BUILDS ON: Exercise 150 — Higher-Order Functions (functions as design units)
# 🚀 NEXT: Exercise 152 — The Unique Collector
