# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOG": 140,
    "AMZN": 160
}

total_investment = 0

print("Welcome to the Stock Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock symbol. Try again.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    investment = stock_prices[stock] * quantity
    total_investment += investment
    print(f"{quantity} shares of {stock} = ${investment}")

print("\nTotal Investment Value: $", total_investment)

save_choice = input("Do you want to save the result to a file? (yes/no): ").lower()
if save_choice == "yes":
    with open("investment_summary.txt", "w") as file:
        file.write(f"Total Investment Value: ${total_investment}\n")
    print("Result saved to investment_summary.txt")