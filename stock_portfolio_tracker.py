# ============================================
#   STOCK PORTFOLIO TRACKER
#   CodeAlpha Internship — Task 2
#   Author: Intern
# ============================================

import csv
import os
from datetime import datetime

# ── Hardcoded stock prices (USD) ─────────────
STOCK_PRICES = {
    "AAPL":  180,   # Apple
    "TSLA":  250,   # Tesla
    "GOOGL": 140,   # Google
    "AMZN":  185,   # Amazon
    "MSFT":  420,   # Microsoft
    "META":  500,   # Meta
    "NFLX":  650,   # Netflix
    "NVDA":  900,   # NVIDIA
}

portfolio = {}  # { stock_name: quantity }

# ── Helper: show available stocks ────────────
def show_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 30)
    print(f"  {'Symbol':<8} {'Company':<12} {'Price (USD)'}")
    print("-" * 30)
    companies = {
        "AAPL": "Apple", "TSLA": "Tesla", "GOOGL": "Google",
        "AMZN": "Amazon", "MSFT": "Microsoft", "META": "Meta",
        "NFLX": "Netflix", "NVDA": "NVIDIA"
    }
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} {companies[symbol]:<12} ${price}")
    print("-" * 30)

# ── Feature 1: Add stock ──────────────────────
def add_stock():
    show_available_stocks()
    symbol = input("\nEnter stock symbol (e.g. AAPL): ").upper().strip()

    if symbol not in STOCK_PRICES:
        print(f"❌  '{symbol}' not found in our stock list!")
        return

    try:
        qty = int(input(f"Enter quantity for {symbol}: ").strip())
        if qty <= 0:
            print("❌  Quantity must be a positive number!")
            return
    except ValueError:
        print("❌  Invalid quantity. Please enter a number.")
        return

    if symbol in portfolio:
        portfolio[symbol] += qty
        print(f"✅  Added {qty} more shares of {symbol}. Total: {portfolio[symbol]} shares.")
    else:
        portfolio[symbol] = qty
        print(f"✅  {symbol} added — {qty} shares @ ${STOCK_PRICES[symbol]} each.")

# ── Feature 2: Remove stock ───────────────────
def remove_stock():
    if not portfolio:
        print("⚠  Your portfolio is empty!")
        return

    symbol = input("Enter stock symbol to remove: ").upper().strip()
    if symbol not in portfolio:
        print(f"❌  {symbol} is not in your portfolio.")
        return

    del portfolio[symbol]
    print(f"✅  {symbol} removed from portfolio.")

# ── Feature 3: View portfolio ─────────────────
def view_portfolio():
    if not portfolio:
        print("\n⚠  Your portfolio is empty! Add some stocks first.")
        return

    total_investment = 0
    print("\n" + "=" * 55)
    print("          📊  YOUR STOCK PORTFOLIO")
    print("=" * 55)
    print(f"  {'Symbol':<8} {'Qty':<8} {'Price/Share':<15} {'Total Value'}")
    print("-" * 55)

    for symbol, qty in portfolio.items():
        price       = STOCK_PRICES[symbol]
        total_value = price * qty
        total_investment += total_value
        print(f"  {symbol:<8} {qty:<8} ${price:<14} ${total_value:,.2f}")

    print("-" * 55)
    print(f"  {'TOTAL INVESTMENT':<30} ${total_investment:,.2f}")
    print("=" * 55)

# ── Feature 4: Save to CSV ────────────────────
def save_to_csv():
    if not portfolio:
        print("⚠  Portfolio is empty. Nothing to save!")
        return

    filename  = "portfolio_result.csv"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_investment = 0

    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Symbol", "Quantity", "Price Per Share (USD)", "Total Value (USD)"])

        for symbol, qty in portfolio.items():
            price       = STOCK_PRICES[symbol]
            total_value = price * qty
            total_investment += total_value
            writer.writerow([symbol, qty, price, total_value])

        writer.writerow([])
        writer.writerow(["Generated On", timestamp])
        writer.writerow(["TOTAL INVESTMENT", "", "", total_investment])

    print(f"\n✅  Portfolio saved to '{filename}' successfully!")

# ── Feature 5: Save to TXT ───────────────────
def save_to_txt():
    if not portfolio:
        print("⚠  Portfolio is empty. Nothing to save!")
        return

    filename         = "portfolio_result.txt"
    timestamp        = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_investment = 0

    with open(filename, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("       STOCK PORTFOLIO REPORT\n")
        f.write(f"       Generated: {timestamp}\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"{'Symbol':<10} {'Qty':<8} {'Price':<12} {'Total'}\n")
        f.write("-" * 50 + "\n")

        for symbol, qty in portfolio.items():
            price       = STOCK_PRICES[symbol]
            total_value = price * qty
            total_investment += total_value
            f.write(f"{symbol:<10} {qty:<8} ${price:<11} ${total_value:,.2f}\n")

        f.write("-" * 50 + "\n")
        f.write(f"TOTAL INVESTMENT:              ${total_investment:,.2f}\n")
        f.write("=" * 50 + "\n")

    print(f"\n✅  Portfolio saved to '{filename}' successfully!")

# ── Main Menu ─────────────────────────────────
def main():
    print("\n" + "=" * 45)
    print("   💹  STOCK PORTFOLIO TRACKER")
    print("      CodeAlpha Internship — Task 2")
    print("=" * 45)

    while True:
        print("\n📌 MENU:")
        print("  1. Add Stock")
        print("  2. Remove Stock")
        print("  3. View Portfolio & Total Investment")
        print("  4. Save to CSV file")
        print("  5. Save to TXT file")
        print("  6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if   choice == "1": add_stock()
        elif choice == "2": remove_stock()
        elif choice == "3": view_portfolio()
        elif choice == "4": save_to_csv()
        elif choice == "5": save_to_txt()
        elif choice == "6":
            print("\n👋 Thank you for using Stock Portfolio Tracker. Goodbye!\n")
            break
        else:
            print("⚠  Invalid choice. Please enter a number between 1 and 6.")

# ── Entry Point ───────────────────────────────
if __name__ == "__main__":
    main()
