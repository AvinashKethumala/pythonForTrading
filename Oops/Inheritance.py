class StockData:
    def __init__(self, stockName, stockPrice, stockQuantity):
        self.stockName = stockName
        self.stockPrice = stockPrice
        self.stockQuantity = stockQuantity

    def currentValue(self):
        return self.stockPrice * self.stockQuantity

class GrowthStock(StockData):
    def __init__(self, stockName, stockPrice, stockQuantity, growthRate):
        super().__init__(stockName, stockPrice, stockQuantity)
        self.growthRate = growthRate

    def projectedValue(self):
        return self.currentValue() * self.growthRate


exe1 = GrowthStock("Tata Power", 450, 10, 10)
print(f'Project Growth of stock {exe1.stockName} is {exe1.projectedValue()}')
