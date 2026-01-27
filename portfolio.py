# Stock prices (hardcoded dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 130,
    "AMZN": 120,
    "MSFT": 200
}

# Store user's portfolio
portfolio = {}

print("📊 Welcome to Stock Portfolio Tracker!")

# User input: how many stocks they want to enter
n = int(input("How many different stocks do you want to enter? "))

# Loop to take stock names and quantity
for i in range(n):
    stock = input(f"Enter stock symbol #{i+1}: ").upper()
    qty = int(input(f"Enter quantity of {stock}: "))
    
    # Check if stock exists in dictionary
    if stock in stock_prices:
        portfolio[stock] = qty
    else:
        print(f"⚠️ {stock} price not available. Skipping.")

# Calculate total investment
total_investment = 0
print("\n💼 Your Portfolio:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    investment = price * qty
    total_investment += investment
    print(f"{stock}: {qty} shares × ${price} = ${investment}")

print(f"\n💰 Total Investment Value: ${total_investment}")

# Optional: save to file
save_file = input("Do you want to save the portfolio to a file? (yes/no): ").lower()
if save_file == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Your Stock Portfolio:\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            investment = price * qty
            file.write(f"{stock}: {qty} shares × ${price} = ${investment}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}\n")
    print("✅ Portfolio saved to portfolio.txt")
