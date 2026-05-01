class MyTradingBot:
    def __init__(self, name, strategy):
        self.name = name
        self.strategy = strategy
    def execute(self,price):
        action = self.strategy.evaluate(price)
        print(f'{self.name} is executing a {action} action')



class AwesomeStrategy:
    def __init__(self, thresold):
        self.thresold = thresold

    def evaluate(self, latestPrice):
        if latestPrice > self.thresold:
           return "Buy"
        else:
           return "Sell"

strategy = AwesomeStrategy(100)
myBot = MyTradingBot("Awesome Strategy", strategy)
myBot.execute(105)


