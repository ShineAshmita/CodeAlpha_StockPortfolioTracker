# ============================================================
#   CodeAlpha Internship — Task 2: Stock Portfolio Tracker
#   Author  : (Your Name)
#   GitHub  : CodeAlpha_StockPortfolioTracker
# ============================================================

import csv
import os
from datetime import datetime

# ---------- Hardcoded stock prices (USD) ----------
STOCK_PRICES = {
    "AAPL":  182.50,   # Apple
    "TSLA":  248.75,   # Tesla
    "GOOGL": 175.20,   # Alphabet (Google)
    "MSFT":  415.60,   # Microsoft
    "AMZN":  192.30,   # Amazon
    "NFLX":  645.00,   # Netflix
    "META":  520.10,   # Meta
    "NVDA":  875.40,   # NVIDIA
}

portfolio = {}   # { ticker: {"quantity": int, "price": float} }


# ──────────────────────────────────────────────────────────
#  Helper utilities
# ──────────────────────────────────────────────────────────

def show_available_stocks():
    """Print the list of supported tickers with current prices."""
    print("\n  ┌─────────────────────────────────────┐")
    print("  │     Available Stocks & Prices (USD) │")
    print("  ├──────────┬──────────────────────────┤")
    print("  │  Ticker  │  Price                   │")
    print("  ├──────────┼──────────────────────────┤")
    for ticker, price in STOCK_PRICES.items():
        print(f"  │  {ticker:<8}│  ${price:<23.2f}│")
    print("  └──────────┴──────────────────────────┘\n")


def show_portfolio():
    """Display the current portfolio with a running total."""
    if not portfolio:
        print("\n  [!] Your portfolio is empty.\n")
        return

    total = 0.0
    print("\n  ╔══════════════════════════════════════════════════╗")
    print("  ║              YOUR STOCK PORTFOLIO                ║")
    print("  ╠══════════╦══════════╦══════════╦════════════════╣")
    print("  ║  Ticker  ║  Qty     ║  Price   ║  Value         ║")
    print("  ╠══════════╬══════════╬══════════╬════════════════╣")
    for ticker, data in portfolio.items():
        value = data["quantity"] * data["price"]
        total += value
        print(f"  ║  {ticker:<8}║  {data['quantity']:<8}║  ${data['price']:<7.2f} ║  ${value:<13.2f}║")
    print("  ╠══════════╩══════════╩══════════╩════════════════╣")
    print(f"  ║  TOTAL INVESTMENT VALUE  :  ${total:<20.2f}║")
    print("  ╚═════════════════════════════════════════════════╝\n")


# ──────────────────────────────────────────────────────────
#  Core actions
# ──────────────────────────────────────────────────────────

def add_stock():
    """Add or update a stock in the portfolio."""
    show_available_stocks()
    ticker = input("  Enter stock ticker (e.g. AAPL): ").strip().upper()

    if ticker not in STOCK_PRICES:
        print(f"  [!] '{ticker}' is not in our supported list. Please choose from the table above.")
        return

    try:
        qty = int(input(f"  Enter quantity for {ticker}: ").strip())
        if qty <= 0:
            print("  [!] Quantity must be a positive integer.")
            return
    except ValueError:
        print("  [!] Invalid quantity. Please enter a whole number.")
        return

    price = STOCK_PRICES[ticker]

    if ticker in portfolio:
        portfolio[ticker]["quantity"] += qty
        print(f"  [✓] Updated {ticker}: total quantity = {portfolio[ticker]['quantity']}")
    else:
        portfolio[ticker] = {"quantity": qty, "price": price}
        print(f"  [✓] Added {ticker} × {qty} @ ${price:.2f}")


def remove_stock():
    """Remove a stock from the portfolio."""
    if not portfolio:
        print("\n  [!] Portfolio is empty — nothing to remove.\n")
        return

    ticker = input("  Enter ticker to remove: ").strip().upper()
    if ticker in portfolio:
        del portfolio[ticker]
        print(f"  [✓] {ticker} removed from portfolio.")
    else:
        print(f"  [!] {ticker} not found in your portfolio.")


def save_to_csv():
    """Save the current portfolio to a CSV file."""
    if not portfolio:
        print("\n  [!] Portfolio is empty — nothing to save.\n")
        return

    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    total = 0.0

    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Ticker", "Quantity", "Price (USD)", "Total Value (USD)"])
        for ticker, data in portfolio.items():
            value = data["quantity"] * data["price"]
            total += value
            writer.writerow([ticker, data["quantity"], f"{data['price']:.2f}", f"{value:.2f}"])
        writer.writerow([])
        writer.writerow(["", "", "TOTAL", f"{total:.2f}"])

    print(f"\n  [✓] Portfolio saved to '{filename}' successfully.\n")


def save_to_txt():
    """Save the current portfolio to a plain-text file."""
    if not portfolio:
        print("\n  [!] Portfolio is empty — nothing to save.\n")
        return

    filename = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    total = 0.0
    lines = ["=" * 52,
             "        STOCK PORTFOLIO REPORT",
             f"        Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
             "=" * 52,
             f"{'Ticker':<10} {'Qty':>6} {'Price':>10} {'Value':>14}",
             "-" * 52]

    for ticker, data in portfolio.items():
        value = data["quantity"] * data["price"]
        total += value
        lines.append(f"{ticker:<10} {data['quantity']:>6} ${data['price']:>9.2f} ${value:>13.2f}")

    lines += ["-" * 52,
              f"{'TOTAL INVESTMENT':>38}  ${total:>12.2f}",
              "=" * 52]

    with open(filename, "w") as f:
        f.write("\n".join(lines))

    print(f"\n  [✓] Portfolio saved to '{filename}' successfully.\n")


# ──────────────────────────────────────────────────────────
#  Main menu
# ──────────────────────────────────────────────────────────

def main():
    print("\n" + "=" * 54)
    print("   📈  CodeAlpha — Stock Portfolio Tracker  📈")
    print("=" * 54)

    while True:
        print("\n  ── MENU ──────────────────────────────")
        print("  1. Show available stocks & prices")
        print("  2. Add stock to portfolio")
        print("  3. Remove stock from portfolio")
        print("  4. View portfolio summary")
        print("  5. Save portfolio to CSV")
        print("  6. Save portfolio to TXT")
        print("  0. Exit")
        print("  ─────────────────────────────────────")

        choice = input("  Select an option: ").strip()

        if choice == "1":
            show_available_stocks()
        elif choice == "2":
            add_stock()
        elif choice == "3":
            remove_stock()
        elif choice == "4":
            show_portfolio()
        elif choice == "5":
            save_to_csv()
        elif choice == "6":
            save_to_txt()
        elif choice == "0":
            print("\n  Goodbye! Happy investing! 💰\n")
            break
        else:
            print("  [!] Invalid option. Please enter a number from the menu.")


if __name__ == "__main__":
    main()
