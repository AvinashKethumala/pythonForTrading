# Explain methods taking stocks as example

class Stocks:
    market = "NSE"      #Class Variable

    def __init__(self, stockName, price):
        self.stockName = stockName
        self.price = price

    # instance method
    def showPrice(self):
        return f'Stock Name : {self.stockName} trading at price : {self.price}'

    #class method
    @classmethod
    def showMarket(cls):
        return f'All stocks are listed in {cls.market}'

    # static method
    def calcReturns(buy, sell):
        return ((sell - buy)/buy)*100

stockOne = Stocks("Marksans", 300)
print(stockOne.showPrice())             #Instace Method
print(Stocks.showMarket())              #Class Method
print(Stocks.calcReturns(250, 300))     #Static Method



class Trader:
    def __init__(self, nameInput, tradingStyle):
        self.nameInput = nameInput
        self.tradingStyle = tradingStyle

    def greet(self):
        if self.tradingStyle == "Scalping":
            print("keep it fast and precise", self.nameInput)
        elif self.tradingStyle == "Swing Trading":
            print("Hope you catch the swing", self.nameInput)
        else:
            print("Lots of trading")
        b= Trader("Virat", "Scalping")
        return  b


a = Trader("Avinash", "Scalping")
a.greet()
print(a.nameInput)

c = a.greet()
print(c.nameInput)


class encapsulation:
    def __init__(self, threshold):
        self.__threshold = threshold


en = encapsulation("stock value")

en._encapsulation__threshold





