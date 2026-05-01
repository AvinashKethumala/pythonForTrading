# empty tuple

t = ()
print(t)
print(type(t))  #prints type as tuple

#create a tuple with single item
t = ("tupples")   #this is considered as string
print(type(t))
t = ("tupples",)     #this is considered as tuple
print(type(t))

# Homo
t2 = ("tata", "IRFC", "Suzlon")
print(type(t2))
print(t2)

# hetero
t2 = (250, "IRFC")
print(t2)

# using type conversion - convert from str to tupple
t3 = ("Marksans")
print(type(t3))
print(type(tuple(t3)))  #converted to tuple

# Index
t4 = ("tata", "Marksans", "irfc", "medi")
print(t4[2])

# Slicing
t5 = ("tata", "Marksans", "irfc", "medi")
print(t4[1:3])

# Operations in tuple
tupple1 = (1, "BTC", 1.5, False)
tupple2 = (2, "ETH", 2.5, True)

# + and *
print(tupple1 + tupple2)
print(tupple1 * 2)

# Membership
print("BTC" in tupple1)
print("BTC" not in tupple1)

# Iteration
for i in tupple1:
    print(i)

print("length : ", len(tupple1))

tuple3 = (100, 200, 300, 300)
print(sum(tuple3))
print(min(tuple3))
print(max(tuple3))
print(sorted(tuple3))
print(tuple3.count(300))
print(tuple3.index(200))