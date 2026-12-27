
import csv
import os

# Save the CSV file in the same folder as this Python file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "portfolio_data.csv")

# Sample market prices (not live stock prices)
market = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "MSFT": 420.0,
    "GOOGL": 175.0,
    "AMZN": 190.0
}


# Load portfolio information from CSV
def read_data():
    records = []

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                symbol = row["symbol"]

                if symbol in market:
                    records.append({
                        "symbol": symbol,
                        "shares": int(row["shares"]),
                        "purchase_price": float(row["purchase_price"])
                    })

    return records


# Save portfolio information to CSV
def write_data(records):
    columns = ["symbol", "shares", "purchase_price"]

    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


# Purchase stocks
def purchase_stock(records):
    symbol = input("Enter stock symbol: ").strip().upper()

    if symbol not in market:
        print("Stock not found in the available market list.")
        return

    try:
        shares = int(input("Enter number of shares: "))
        price = float(input("Enter purchase price per share: "))

        if shares <= 0 or price <= 0:
            print("Shares and price must be greater than zero.")
            return

        for item in records:
            if item["symbol"] == symbol:
                old_shares = item["shares"]
                new_shares = old_shares + shares

                total_cost = (
                    old_shares * item["purchase_price"]
                    + shares * price
                )

                item["purchase_price"] = total_cost / new_shares
                item["shares"] = new_shares
                break

        else:
            records.append({
                "symbol": symbol,
                "shares": shares,
                "purchase_price": price
            })

        write_data(records)
        print("Purchase recorded successfully.")

    except ValueError:
        print("Invalid input. Please enter valid numbers.")


# Display portfolio details
def show_portfolio(records):
    if not records:
        print("No stocks available in your portfolio.")
        return

    invested = 0.0
    present_value = 0.0

    print("\n========== MY INVESTMENTS ==========")

    print("{:<10} {:<10} {:<14} {:<14} {:<12}".format(
        "Symbol", "Shares", "Buy Price",
        "Market Price", "Profit/Loss"
    ))

    for item in records:
        symbol = item["symbol"]
        shares = item["shares"]
        buy_price = item["purchase_price"]
        current_price = market[symbol]

        cost = shares * buy_price
        value = shares * current_price
        difference = value - cost

        invested += cost
        present_value += value

        print("{:<10} {:<10} {:<14.2f} {:<14.2f} {:<12.2f}".format(
            symbol, shares, buy_price, current_price, difference
        ))

    print("-----------------------------------------------")
    print("Amount Invested : Rs.", round(invested, 2))
    print("Current Worth   : Rs.", round(present_value, 2))
    print("Net Profit/Loss : Rs.", round(present_value - invested, 2))


# Sell stocks
def sell_stock(records):
    symbol = input("Enter stock symbol to sell: ").strip().upper()

    for item in records:
        if item["symbol"] == symbol:

            try:
                shares = int(input("Enter shares to sell: "))

                if shares <= 0 or shares > item["shares"]:
                    print("Invalid number of shares.")
                    return

                item["shares"] -= shares

                if item["shares"] == 0:
                    records.remove(item)

                write_data(records)
                print("Stock sale recorded successfully.")
                return

            except ValueError:
                print("Please enter a valid quantity.")

    print("Stock not found in your portfolio.")


# Main program
def main():
    records = read_data()

    while True:
        print("\n========== PORTFOLIO MANAGER ==========")
        print("1. Purchase Stock")
        print("2. View Investments")
        print("3. Sell Stock")
        print("4. Save Portfolio")
        print("5. Exit")

        option = input("Choose an option: ").strip()

        if option == "1":
            purchase_stock(records)

        elif option == "2":
            show_portfolio(records)

        elif option == "3":
            sell_stock(records)

        elif option == "4":
            write_data(records)
            print("Portfolio data saved successfully.")

        elif option == "5":
            write_data(records)
            print("Portfolio saved. Goodbye!")
            break

        else:
            print("Invalid selection. Choose from 1 to 5.")


if __name__ == "__main__":
    main()
