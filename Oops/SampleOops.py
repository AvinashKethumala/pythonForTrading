
class TradingStrategy:
    def __init__(self, symbol, amount):
        self.symbol = symbol
        self.amount = amount
        self.position = 0

    def buy(self, price, quantity):
        if self.amount >= price*quantity:
            self.position += quantity
            self.amount -= price*quantity
            print(f'Bought {quantity} of {self.symbol} at {price} now holding {self.position} and remaining amount {self.amount} ')
        else:
            print("Do not have required amount")

    def sell(self, price, quantity):
        if self.position >= quantity:
            self.position -= quantity
            self.amount += price*quantity
            print(f'Sold {quantity} of {self.symbol} at { price} now holding {self.position} and remaining amount {self.amount}')
        else:
            print("Do not have required quantity")

momentum = TradingStrategy("TATA Power", 10000)

print("Symbol : ", momentum.symbol)
print("Amount : ", momentum.amount)

momentum.buy(500, 5)
momentum.sell(1000, 2)
