stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400
}

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available Stocks:", stock_prices)
stock_name = input("Enter stock name: ").upper()

quantity = int(input("Enter quantity: "))
if stock_name in stock_prices:
    total = stock_prices[stock_name] * quantity

    print("Stock Price:", stock_prices[stock_name])
    print("Total Investment:", total)

    with open("investment.txt", "w") as file:
        file.write("STOCK PORTFOLIO TRACKER\n")
        file.write("Stock Name: " + stock_name + "\n")
        file.write("Quantity: " + str(quantity) + "\n")
        file.write("Total Investment: " + str(total) + "\n")

    print("Result saved successfully!")

else:
    print("Stock not found!")