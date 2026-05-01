

# Functions Storing
def buyStock(stock):
    return f"Buy: {stock}"
def sellStock(stock):
    return(stock)

actions = {"Buy" : buyStock, "sell" : sellStock}
print(actions["sell"]("Infy"))
print(actions["Buy"]("Infy"))


# Returning Function

def stockStrategy(strategy):

    def momentumFunction():
        return "Stock Momentum"

    def movingAverageFunction():
        return "Stock Moving Average"

    if strategy == "momentum":
        print(momentumFunction())
    else:
        print(movingAverageFunction())

strat = stockStrategy("momentum")
print(strat)


# Function as Arguement
def movingAverageStrategy(price):
    return sum(price)/len(price)

def executeMovingAverage(strategy):
    return strategy(price)

price = [10, 20, 30]

print("execute Moving Average : ", executeMovingAverage(movingAverageStrategy))


# Re-Assign

def averagePrice(price1, price2):
    return price1 + price2

sumAvg = averagePrice(2,3)
print("SumAverage : ", sumAvg)

# Storring
def buyStock(stock):
    return f"Buy {stock}"
def sellStock(stock):
    return f"Sell {stock}"
actions = {"buy":buyStock,"sell":sellStock}
print(actions["sell"]("BTC"))

# returning a function

def strategyReturning(strategyName):

    def simpleMovingAverage():
        return "simpleAverage"
    def exponentialMovingAverage():
        return "exponentialAverage"

    if strategyName == "Momentum":
       return simpleMovingAverage
    else:
        return exponentialMovingAverage

print(strategyReturning("Momentum"))

# lambda
# filters
# reduce