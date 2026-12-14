# Inventory & Stock Monitoring System

**LEARNDEPTH ACADEMY LLP – Python Internship Project 05**

A menu-driven command-line application for managing warehouse products, recording stock receipts/issues, monitoring reorder levels, calculating inventory valuation, and exporting reports.

## Requirements covered

- Product catalogue: SKU, product name, category, unit cost, current quantity, reorder level
- Stock received and stock issued with date and reference number
- Stock validation: positive movement quantities; issue cannot exceed available stock
- Low-stock and out-of-stock alerts
- Product-wise and total warehouse inventory valuation
- Replenishment recommendation
- Stock movement history for audit
- CSV reports

## Python concepts

Variables, data types, operators, strings, conditions, loops, lists, dictionaries, functions, validation, and CSV file handling.

## Project structure

```text
Inventory_Stock_Monitoring_System/
├── main.py
├── README.md
├── data/
│   ├── products.csv
│   └── movements.csv
└── reports/
```

## Run in VS Code (Windows)

1. Install Python 3 from https://www.python.org/downloads/ and select **Add Python to PATH** during installation.
2. Install Visual Studio Code and open this project folder.
3. Open **Terminal → New Terminal**.
4. Check Python:

   ```bash
   python --version
   ```

5. Run the application:

   ```bash
   python main.py
   ```

No third-party packages are required.

## Menu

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

## Business rules and assumptions

- SKU values must be unique.
- Unit cost must be greater than zero.
- Opening quantity and reorder level may be zero.
- Every stock movement quantity must be greater than zero.
- An issue is rejected if it exceeds current available stock.
- Reference numbers must be unique.
- Movement dates use `YYYY-MM-DD`; blank date input uses today's date.
- A product is low-stock when `0 < current quantity <= reorder level`.
- A product is out-of-stock when current quantity is zero.
- Replenishment target is defined in this implementation as twice the configured reorder level. This is a stated project assumption because the assignment asks for a target-level recommendation but does not specify the target formula.
- The sample CSV files contain fictional data for demonstration.

## Reports generated

Use menu option 9. CSV reports are saved in `reports/`:
- `current_stock_report.csv`
- `movement_ledger.csv`
- `low_stock_alerts.csv`
- `replenishment_report.csv`
- `inventory_valuation.csv`

## Testing checklist

- Add a product with a new SKU.
- Try adding a duplicate SKU.
- Receive stock and confirm quantity increases.
- Issue stock and confirm quantity decreases.
- Try issuing more than available stock; the transaction must be rejected.
- Enter zero or a negative movement quantity; it must be rejected.
- Enter an unknown SKU; it must be rejected.
- Check low-stock and out-of-stock reports.
- Export reports and open the CSV files.

## Important note about sample data

The sample catalogue starts with 25 fictional products, including normal, low-stock, and out-of-stock examples. The sample movement ledger demonstrates receipt and issue records. When you run the program for the first time, it creates the sample data files only if `data/products.csv` does not already exist.
