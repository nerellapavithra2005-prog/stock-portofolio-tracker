# TASK 2: Stock Portfolio Tracker

# Hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

# Function to calculate total investment
def calculate_investment():
    print("📊 Welcome to Stock Portfolio Tracker!")
    print("Available Stocks and Prices (USD):")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

    portfolio = {}
    total_value = 0

    while True:
        stock_name = input("\nEnter stock symbol (or 'done' to finish): ").upper()
        if stock_name == "DONE":
            break
        if stock_name not in stock_prices:
            print("⚠️ Stock not found! Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            portfolio[stock_name] = quantity
        except ValueError:
            print("❌ Please enter a valid number.")

    # Calculate total investment
    print("\nYour Portfolio Summary:")
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")
        total_value += value

    print(f"\n💰 Total Investment Value: ${total_value}")

    # Optional: Save result to file
    save = input("\nDo you want to save the result to a file? (y/n): ").lower()
    if save == "y":
        with open("portfolio_summary.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock}: {qty} × ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
            f.write(f"\nTotal Investment: ${total_value}\n")
        print("✅ Summary saved to 'portfolio_summary.txt'")

# Run the tracker
calculate_investment()
