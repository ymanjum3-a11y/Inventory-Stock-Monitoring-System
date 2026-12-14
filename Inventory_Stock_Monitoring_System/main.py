"""
Inventory & Stock Monitoring System
LEARNDEPTH ACADEMY LLP - Python Internship Project 05

Run:
    python main.py

Uses Python fundamentals: variables, operators, conditions, loops, lists,
dictionaries, functions, validation, and CSV file handling.
"""

import csv
import os
from datetime import datetime

DATA_DIR = "data"
REPORT_DIR = "reports"
PRODUCT_FILE = os.path.join(DATA_DIR, "products.csv")
MOVEMENT_FILE = os.path.join(DATA_DIR, "movements.csv")

PRODUCT_FIELDS = ["sku", "name", "category", "unit_cost", "quantity", "reorder_level"]
MOVEMENT_FIELDS = ["reference", "date", "sku", "movement_type", "quantity", "note"]


def ensure_folders():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(REPORT_DIR, exist_ok=True)


def read_csv(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_csv(filename, fieldnames, rows):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def save_products(products):
    write_csv(PRODUCT_FILE, PRODUCT_FIELDS, products)


def save_movements(movements):
    write_csv(MOVEMENT_FILE, MOVEMENT_FIELDS, movements)


def load_products():
    products = read_csv(PRODUCT_FILE)
    for product in products:
        product["unit_cost"] = float(product["unit_cost"])
        product["quantity"] = int(product["quantity"])
        product["reorder_level"] = int(product["reorder_level"])
    return products


def load_movements():
    return read_csv(MOVEMENT_FILE)


def seed_sample_data():
    """Create 25 fictional products and sample stock movements on first run."""
    if os.path.exists(PRODUCT_FILE):
        return

    sample_products = [
        ["SKU001", "Wireless Mouse", "Electronics", 450, 32, 10],
        ["SKU002", "USB Keyboard", "Electronics", 650, 18, 8],
        ["SKU003", "USB-C Cable", "Accessories", 120, 7, 10],
        ["SKU004", "HDMI Cable", "Accessories", 180, 0, 8],
        ["SKU005", "Laptop Stand", "Accessories", 850, 14, 5],
        ["SKU006", "Notebook A5", "Stationery", 45, 80, 20],
        ["SKU007", "Blue Pen", "Stationery", 12, 150, 30],
        ["SKU008", "Office Chair", "Furniture", 4200, 9, 5],
        ["SKU009", "Desk Lamp", "Electronics", 780, 6, 8],
        ["SKU010", "Webcam", "Electronics", 1600, 12, 4],
        ["SKU011", "Headphones", "Electronics", 1250, 22, 7],
        ["SKU012", "Power Bank", "Electronics", 1100, 5, 6],
        ["SKU013", "Monitor 24 inch", "Electronics", 7800, 11, 3],
        ["SKU014", "Ethernet Cable", "Accessories", 90, 40, 12],
        ["SKU015", "Printer Paper", "Stationery", 280, 16, 10],
        ["SKU016", "Stapler", "Stationery", 95, 25, 8],
        ["SKU017", "Filing Cabinet", "Furniture", 6500, 4, 2],
        ["SKU018", "Whiteboard", "Furniture", 2100, 8, 3],
        ["SKU019", "Laptop Backpack", "Accessories", 1450, 13, 5],
        ["SKU020", "External SSD", "Electronics", 5200, 3, 4],
        ["SKU021", "Mouse Pad", "Accessories", 150, 55, 15],
        ["SKU022", "Desk Organizer", "Stationery", 320, 19, 6],
        ["SKU023", "Router", "Electronics", 2400, 10, 4],
        ["SKU024", "Surge Protector", "Electronics", 550, 2, 5],
        ["SKU025", "Bookshelf", "Furniture", 3800, 6, 2],
    ]

    products = []
    for row in sample_products:
        products.append({
            "sku": row[0], "name": row[1], "category": row[2],
            "unit_cost": float(row[3]), "quantity": int(row[4]),
            "reorder_level": int(row[5])
        })
    save_products(products)

    today = datetime.now().strftime("%Y-%m-%d")
    movements = [
        {"reference": "OPEN-001", "date": today, "sku": "SKU001",
         "movement_type": "RECEIVED", "quantity": "10", "note": "Sample receipt"},
        {"reference": "OPEN-002", "date": today, "sku": "SKU003",
         "movement_type": "ISSUED", "quantity": "3", "note": "Sample issue"},
        {"reference": "OPEN-003", "date": today, "sku": "SKU004",
         "movement_type": "ISSUED", "quantity": "2", "note": "Sample issue; opening stock adjusted"},
    ]
    save_movements(movements)


def find_product(products, sku):
    for product in products:
        if product["sku"].lower() == sku.lower():
            return product
    return None


def get_positive_integer(prompt):
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if number <= 0:
                print("Please enter a whole number greater than zero.")
                continue
            return number
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_non_negative_integer(prompt):
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if number < 0:
                print("Please enter zero or a positive whole number.")
                continue
            return number
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_positive_float(prompt):
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
            if number <= 0:
                print("Please enter an amount greater than zero.")
                continue
            return round(number, 2)
        except ValueError:
            print("Invalid input. Enter a valid amount.")


def get_date():
    while True:
        value = input("Movement date (YYYY-MM-DD, blank for today): ").strip()
        if not value:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


def display_products(products):
    if not products:
        print("No products found.")
        return
    print("\n" + "-" * 105)
    print(f"{'SKU':<10}{'PRODUCT':<23}{'CATEGORY':<17}{'UNIT COST':>12}{'QTY':>9}{'REORDER':>12}{'STATUS':>14}")
    print("-" * 105)
    for p in products:
        status = "OUT OF STOCK" if p["quantity"] == 0 else (
            "LOW STOCK" if p["quantity"] <= p["reorder_level"] else "NORMAL"
        )
        print(f"{p['sku']:<10}{p['name'][:21]:<23}{p['category'][:15]:<17}"
              f"{p['unit_cost']:>12.2f}{p['quantity']:>9}{p['reorder_level']:>12}{status:>14}")
    print("-" * 105)


def add_product(products):
    print("\n--- Add New Product ---")
    sku = input("Enter unique SKU: ").strip().upper()
    if not sku:
        print("SKU cannot be blank.")
        return
    if find_product(products, sku):
        print("This SKU already exists. Product was not added.")
        return
    name = input("Product name: ").strip()
    category = input("Category: ").strip()
    if not name or not category:
        print("Product name and category cannot be blank.")
        return
    unit_cost = get_positive_float("Unit cost: ")
    quantity = get_non_negative_integer("Opening quantity: ")
    reorder_level = get_non_negative_integer("Reorder level: ")
    products.append({
        "sku": sku, "name": name, "category": category,
        "unit_cost": unit_cost, "quantity": quantity,
        "reorder_level": reorder_level
    })
    save_products(products)
    print("Product added successfully.")


def record_movement(products, movements, movement_type):
    print(f"\n--- Stock {movement_type.title()} ---")
    sku = input("Enter product SKU: ").strip()
    product = find_product(products, sku)
    if not product:
        print("Unknown SKU. No stock was changed.")
        return

    quantity = get_positive_integer("Quantity: ")
    if movement_type == "ISSUED" and quantity > product["quantity"]:
        print(f"Insufficient stock. Available quantity: {product['quantity']}.")
        print("Movement rejected; stock remains unchanged.")
        return

    reference = input("Reference number: ").strip()
    if not reference:
        print("Reference number is required.")
        return
    if any(m["reference"].lower() == reference.lower() for m in movements):
        print("Reference number already exists. Movement rejected.")
        return

    movement_date = get_date()
    note = input("Note (optional): ").strip()

    if movement_type == "RECEIVED":
        product["quantity"] += quantity
    else:
        product["quantity"] -= quantity

    movements.append({
        "reference": reference,
        "date": movement_date,
        "sku": product["sku"],
        "movement_type": movement_type,
        "quantity": str(quantity),
        "note": note
    })
    save_products(products)
    save_movements(movements)
    print(f"Stock {movement_type.lower()} successfully. New quantity: {product['quantity']}.")


def show_alerts(products):
    low_stock = [p for p in products if 0 < p["quantity"] <= p["reorder_level"]]
    out_of_stock = [p for p in products if p["quantity"] == 0]
    print("\n--- LOW-STOCK PRODUCTS ---")
    display_products(low_stock)
    print("\n--- OUT-OF-STOCK PRODUCTS ---")
    display_products(out_of_stock)


def show_replenishment(products):
    print("\n--- REPLENISHMENT RECOMMENDATION ---")
    found = False
    print(f"{'SKU':<10}{'PRODUCT':<25}{'CURRENT':>12}{'TARGET':>12}{'NEED TO ORDER':>18}")
    print("-" * 80)
    for p in products:
        if p["quantity"] <= p["reorder_level"]:
            target = p["reorder_level"] * 2
            needed = max(0, target - p["quantity"])
            print(f"{p['sku']:<10}{p['name'][:23]:<25}{p['quantity']:>12}"
                  f"{target:>12}{needed:>18}")
            found = True
    if not found:
        print("No products currently require replenishment.")
    print("-" * 80)
    print("Target policy used: replenish to twice the configured reorder level.")


def show_valuation(products):
    print("\n--- INVENTORY VALUATION ---")
    total_value = 0.0
    for p in products:
        value = p["unit_cost"] * p["quantity"]
        total_value += value
        print(f"{p['sku']:<10} {p['name']:<25} Qty: {p['quantity']:<5} Value: {value:,.2f}")
    print("-" * 75)
    print(f"Total warehouse inventory value: {total_value:,.2f}")


def show_movement_ledger(movements, products):
    print("\n--- STOCK MOVEMENT LEDGER ---")
    if not movements:
        print("No stock movements recorded.")
        return
    product_names = {p["sku"]: p["name"] for p in products}
    print(f"{'REFERENCE':<15}{'DATE':<13}{'SKU':<10}{'PRODUCT':<23}{'TYPE':<12}{'QTY':>7}  NOTE")
    print("-" * 105)
    for m in movements:
        print(f"{m['reference']:<15}{m['date']:<13}{m['sku']:<10}"
              f"{product_names.get(m['sku'], 'Unknown')[:21]:<23}"
              f"{m['movement_type']:<12}{m['quantity']:>7}  {m['note']}")
    print("-" * 105)


def export_reports(products, movements):
    """Export the required reports as CSV files."""
    ensure_folders()
    stock_rows = []
    low_rows = []
    replenish_rows = []
    valuation_rows = []

    for p in products:
        status = "OUT OF STOCK" if p["quantity"] == 0 else (
            "LOW STOCK" if p["quantity"] <= p["reorder_level"] else "NORMAL"
        )
        stock_rows.append({**p, "status": status})
        if p["quantity"] <= p["reorder_level"]:
            low_rows.append({**p, "status": status})
            target = p["reorder_level"] * 2
            replenish_rows.append({
                "sku": p["sku"], "name": p["name"],
                "current_quantity": p["quantity"], "target_quantity": target,
                "quantity_to_order": max(0, target - p["quantity"])
            })
        valuation_rows.append({
            "sku": p["sku"], "name": p["name"], "unit_cost": p["unit_cost"],
            "quantity": p["quantity"], "stock_value": round(p["unit_cost"] * p["quantity"], 2)
        })

    def export(filename, rows, fields):
        with open(os.path.join(REPORT_DIR, filename), "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    export("current_stock_report.csv", stock_rows, PRODUCT_FIELDS + ["status"])
    export("low_stock_alerts.csv", low_rows, PRODUCT_FIELDS + ["status"])
    export("replenishment_report.csv", replenish_rows,
           ["sku", "name", "current_quantity", "target_quantity", "quantity_to_order"])
    export("inventory_valuation.csv", valuation_rows,
           ["sku", "name", "unit_cost", "quantity", "stock_value"])
    export("movement_ledger.csv", movements, MOVEMENT_FIELDS)
    print(f"Reports exported successfully to the '{REPORT_DIR}' folder.")


def print_menu():
    print("""
========== INVENTORY & STOCK MONITORING SYSTEM ==========
1. View all products
2. Add a new product
3. Record stock received
4. Record stock issued
5. View low-stock and out-of-stock alerts
6. View replenishment recommendations
7. View inventory valuation
8. View stock movement ledger
9. Export all reports to CSV
0. Exit
=========================================================
""")


def main():
    ensure_folders()
    seed_sample_data()
    products = load_products()
    movements = load_movements()

    print("Welcome to the Inventory & Stock Monitoring System!")
    print(f"Loaded {len(products)} products and {len(movements)} sample movements.")

    while True:
        print_menu()
        choice = input("Enter your choice (0-9): ").strip()

        if choice == "1":
            display_products(products)
        elif choice == "2":
            add_product(products)
        elif choice == "3":
            record_movement(products, movements, "RECEIVED")
        elif choice == "4":
            record_movement(products, movements, "ISSUED")
        elif choice == "5":
            show_alerts(products)
        elif choice == "6":
            show_replenishment(products)
        elif choice == "7":
            show_valuation(products)
        elif choice == "8":
            show_movement_ledger(movements, products)
        elif choice == "9":
            export_reports(products, movements)
        elif choice == "0":
            print("Thank you for using the Inventory & Stock Monitoring System.")
            break
        else:
            print("Invalid choice. Please select a number from 0 to 9.")


if __name__ == "__main__":
    main()
