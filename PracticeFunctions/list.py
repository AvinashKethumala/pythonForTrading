tradeLogsHetrogeneousList = [100, "TATA", 120, True]  #multiple data types
tradeLogsHomogemeousList = ["100", "TATA", "120", "True"]  #All are string

# Indexing
tradeLogs = [[100, "TATA", 120, True], 200, 300]
print(tradeLogs[1])
print(tradeLogs[0])
print(tradeLogs[0][1])
print(tradeLogs[-3])
print(tradeLogs[-3][-3])

# Slicing
print("Slicing", tradeLogs[0:2])

# Adding items to list
# Append
# extend
# insert

# Append
tradeLogsAdding = ["TATA", 200, 300]
tradeLogsAdding.append("Avinash")
print(tradeLogsAdding)

# Extend
insertListItems = ["Stocks", "Invested"]
tradeLogsAdding.extend(insertListItems)
print(tradeLogsAdding)

# tradeLogsAdding.extend("insertListItems")
# print(tradeLogsAdding)

# Insert
tradeLogsAdding.insert(2, "Buy")
print(tradeLogsAdding)

# Edit Items
# Edit with index
tradeLogsAdding[0] = "Marksans"
print(tradeLogsAdding)

tradeLogsEdit = [[100, "TATA", 120, True], 200, 300]
tradeLogsEdit[0][1] = "Marksans"
print(tradeLogsEdit)

# Edit with Slicing
tradeLogsEdit[0][:] = [200, "MediAssit", 250, True]
print(tradeLogsEdit)

tradeLogsEdit[0][:] = [200, "MediAssit"]
print(tradeLogsEdit)

# Deleting
tradeLogsEdit[0][:] = [200, "MediAssit"]
del tradeLogsEdit
# print(tradeLogsEdit)

# Delete with Index
tradeLogsIndexDel = [[100, "TATA", 120, True], 200, 300]
del tradeLogsIndexDel[1]
print("Deleted index 2 : ", tradeLogsIndexDel)

# Delete with Slicing
del tradeLogsIndexDel[0][1:3]
print("Deleted slicing : ", tradeLogsIndexDel)

# remove
tradeLogsIndexDel.remove(300)
print("remove : ", tradeLogsIndexDel)

# pop
tradePop = ["tata", "Marksans", "IRFC", "Medi"]
print(tradePop.pop())

# operations on lists
# Arithmetic(+, *)
# MemberShip
# Loop

# Arithmetic
stocks = ["Tata", "Marksans", "IRFC"]
stocks2 = ["Cyient", "Infy"]
stocks3 = stocks2 + stocks
print("Adding 2 list : ", stocks3)
print("Multiplying : ", stocks * 2)

# Loop
for i in stocks3:
    print("Print all stocks in stocks3 : ", i)

# Functions in list
stock4 = ["TATA", "ITC", "IRFC"]
print("Length : ", len(stock4))
price = [100, 200, 300]
print("Min : ", min(price))
print("Max : ", max(price))
print("Sorting : ", sorted(stock4))

price = [100, 200, 300, 100, 200, 300, 100, 200, 300]
print("Count : ", price.count(100))

price = [100, 200, 300, 100, 200, 300, 100, 200, 300]
print(price.reverse())

# List Comprehension
comprehesionList = [i for i in range(1,11)]
print(comprehesionList)

comprehesionList = []
for i in range(1,11):
    comprehesionList.append(i)
print(comprehesionList)

# example
v = [2, 3, 4, 5]
s = -3
calcList = [i*s for i in v]
print(calcList)

# List of squares
squares = [1, 2, 3, 4, 5]
squresList = [i*i for i in squares]
print(squresList)

# Zip - need to learn