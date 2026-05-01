# Create variables:
# stock = "INFY"
# price = 1550
# shares = 10
# Print total investment.

stock = "Infy"
price = 1550
sharesPurchased = 10
totalInvestment = price * sharesPurchased
print(f"Total Investment for the {sharesPurchased} {stock} stocks purchased", totalInvestment)

# Store closing prices in a list: [1500, 1520, 1490, 1550]
# Print highest & lowest price.

stockPriceList = [1500, 1520, 1490, 1550]
print("Maximum price of stock : ", max(stockPriceList))
print("Minimum price od stock : ", min(stockPriceList))

def calculateReturns():
    buy = int(input("Enter Buy Price : "))
    sell = int(input("Enter Sell Price : "))
    return ((sell - buy)/buy)*100


print("returns : ", calculateReturns(), "%")

def calcReturns(buy, sell):
    return ((sell - buy)/buy)*100

print("Returns : ", calcReturns(150, 250), "%")
