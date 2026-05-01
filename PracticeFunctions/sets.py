# Empty set
s1 = set()
print(s1)
print(type(s1))


s1 = {'apple', 'meta', 'amzn'}
print(s1)
# s1 = {'apple', 'meta', {'google', 'rapido'}}   #this gives an error as sets cannot contain immutable data types
# print(s1)

s1 = {'apple', 'meta', ('google', 'rapido')}   #this can have tuples in it as it is mutable, print order depnds on hashing
print(s1)

# type conversion
s3 = 'apple'
print(type(s3))
print(s3)
s3 = set('apple')
print(type(s3))
print(s3)       #removes duplicates then o/p = {'l', 'p', 'e', 'a'}

# Accessing item in set
# as sets donot have any order accessing them with index is not possible
stock = {'TATA', 250, 300, True}    # to access items in sets need tpo convert it to list

# Adding items to sets
stock = {'TATA', 250, 300, True}
# add
stock.add("ETH")        #can add only 1 element
print(stock)

#update
# stock.update('Power', 'Motors')     #can update multiple items
# print((stock))
stock.update(['Power', 'Motors'])     #can update in form of liat to get exact string - multiple items
print((stock))

# Delete items
# cannot delete the item in set but can del whole pf set.

# discard
stock.discard('Power')
print(stock)
stock.remove('ETH')
print(stock)
stock.discard(50)
print(stock)

# SET Operations
stock1 = {'tata', 'marksans', 'mediassist'}
stock2 = {'tata', 'marksans', 'mediassist', 'cyient', 'infy'}
# Union(|)
print("union of : ", stock1|stock2)
# Intersection (stock1 & stock2)
print("Intersection of : ", stock1 & stock2)
# Difference (stock1 - stock2)
print("Difference  of stock1 - stock2: ", stock1 - stock2)
print("Difference  of stock2 - stock1: ", stock2 - stock1)
# Symmetric difference (^)
print("Symmetric difference of stock1 ^ stock2: ", stock1 ^ stock2)
print("Symmetric difference of stock2 ^ stock1: ", stock2 ^ stock1)

# Membership
print('tata' in stock1)

# Iteration
for i in stock1:
    print(i)


# Set functions
price = {100, 300, 200}
print("lenght : ", len(price))
print("Min Value : ", min(price))
print("Max Value : ", max(price))
print("Sorted : ", sorted(price))
print("Sum : ", sum(price))


stock1 = {'tata', 'marksans', 'mediassist'}
stock2 = {'tata', 'marksans', 'mediassist', 'cyient', 'infy'}

# IsDisJoint
print("IsDisJoint : ", stock1.isdisjoint(stock2))
# IsSubSet
print("IsSubSet : ", stock1.issubset(stock2))
print("IsSubSet : ", stock2.issubset(stock1))
# IsSuperSet
print("IsSuperSet : ", stock1.issuperset(stock2))
print("IsSuperSet : ", stock2.issuperset(stock1))
