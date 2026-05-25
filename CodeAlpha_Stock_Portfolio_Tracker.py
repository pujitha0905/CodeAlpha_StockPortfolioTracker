stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker")

# Number of stocks user wants to enter
n = int(input("How many stocks do you want to add? "))

# Open file to save results
file = open("portfolio.txt", "w")

file.write("Stock Portfolio Details\n")
file.write("------------------------\n")

# Loop for stock input
for i in range(n):

    stock_name = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    # Check if stock exists
    if stock_name in stock_prices:

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        print("Investment for", stock_name, "=", investment)

        # Save to file
        file.write(f"{stock_name} - Quantity: {quantity}, Investment: {investment}\n")

    else:
        print("Stock not found!")

# Display total investment
print("\nTotal Investment Value =", total_investment)

# Save total
file.write(f"\nTotal Investment Value = {total_investment}")

# Close file
file.close()

print("Portfolio saved in portfolio.txt file")