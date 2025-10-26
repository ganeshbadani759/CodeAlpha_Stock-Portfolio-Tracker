stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 120,
    "AMZN": 130
}

portfolio = {}

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", ', '.join(stock_prices.keys()))

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print("Stock not found. Please enter a valid symbol.")
        continue
    try:
        qty = int(input(f"Enter quantity for {stock}: "))
        if qty < 0:
            print("Quantity can't be negative.")
            continue
        if stock in portfolio:
            portfolio[stock] += qty
        else:
            portfolio[stock] = qty
    except ValueError:
        print("Invalid quantity. Please enter a number.")

total_investment = sum(qty * stock_prices[symbol] for symbol, qty in portfolio.items())

print("\nYour Portfolio Summary:")
for symbol, qty in portfolio.items():
    value = qty * stock_prices[symbol]
    print(f"{symbol}: {qty} shares x {stock_prices[symbol]} = {value}")
print(f"Total Investment Value: {total_investment}")

# Optionally save to file
save = input("\nDo you want to save this summary to a file? (y/n): ").lower()
if save == 'y':
    filename = "portfolio_summary.txt"
    with open(filename, "w") as f:
        f.write("Stock Portfolio Summary\n")
        for symbol, qty in portfolio.items():
            value = qty * stock_prices[symbol]
            f.write(f"{symbol}: {qty} shares x {stock_prices[symbol]} = {value}\n")
        f.write(f"Total Investment Value: {total_investment}\n")
    print(f"Summary saved to {filename}")
