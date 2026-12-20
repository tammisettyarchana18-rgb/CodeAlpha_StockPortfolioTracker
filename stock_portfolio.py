
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400
}

portfolio = {}

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")

for stock in stock_prices:
    print(stock, "- Rs.", stock_prices[stock])

print("\nEnter DONE to finish.")

while True:
    stock_name = input("\nEnter stock name: ").strip().upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity

    except ValueError:
        print("Please enter a valid number!")

if not portfolio:
    print("\nNo stocks added.")

else:
    total_investment = 0

    print("\n========== PORTFOLIO SUMMARY ==========")

    for stock in portfolio:
        price = stock_prices[stock]
        quantity = portfolio[stock]
        investment = price * quantity

        total_investment += investment

        print(stock, "| Price:", price,
              "| Quantity:", quantity,
              "| Investment:", investment)

    print("---------------------------------------")
    print("Total Investment: Rs.", total_investment)

    with open("portfolio_summary.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")

        for stock in portfolio:
            price = stock_prices[stock]
            quantity = portfolio[stock]
            investment = price * quantity

            file.write(
                f"{stock} | Price: {price} | "
                f"Quantity: {quantity} | Investment: {investment}\n"
            )

        file.write(f"\nTotal Investment: Rs. {total_investment}")

    print("\nPortfolio saved successfully!")
