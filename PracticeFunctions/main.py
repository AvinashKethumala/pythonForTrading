import keyword
import math
import random
import datetime



print("Hey Avinash", 186, 2.00, ["Avinash", "Virat", "Rohit"], {"key" : "value"})

print("Hey Avinash", 186, 2.00, ["Avinash", "Virat", "Rohit"], {"key" : "value"}, sep="-")


# Datatypes

# Integers
print(1)
print(type(1))

# float
print(1.2)
print(type(1.2))

#string
print("Avinash")
print(type("Avinash"))

# Boolean
print(True)
print(type(True))

# Complex
complexNumber = 2+3j
print(complexNumber)
print(complexNumber.real)   #prints real number
print(complexNumber.imag)   #print imag number
print((type(complexNumber)))

# list
listVar = [1, 2, "Avinash", 1.2]
print(listVar)
print((type(listVar)))

# tuples
tuplesVar = (1, 2, "Avinash", 1.2)
print(tuplesVar)
print((type(tuplesVar)))

# sets
setsVar = {1, 2, "Avinash", 1.2}
print(setsVar)
print((type(setsVar)))

# dictionary
dict = {"key1":1, "key2":2, "key3":"Aviansh"}
print(dict)
print(dict.keys())      #Print only keys
print(dict.values())    #Print only values
# o/p:
# 1
# <class 'int'>
# 1.2
# <class 'float'>
# Avinash
# <class 'str'>
# True
# <class 'bool'>

# currentPrice = input("What is current price of Tata Power?")    #takes input as String
# yesterdatPrice = input("What ie Yesterdy price of Tata Power")  #Explicit Type Conversion: to change input to int - int(input(""What ie Yesterdy price of Tata Power"))
# difference = int(currentPrice) - int(yesterdatPrice)            #Converting String to int
# print(difference)

#Two type conversion Implicit and Explicit
a= 10
b= 20

# Arithmetic Operator
# + - Addition
print("Addition : ", a+b)
# - -Subtraction
print("Subtraction : ", a-b)
# * - Multiplication
print("Multiplication : ", a*b)
# / - Division
print("Division : ", a/b)
# % - Modulus
print("Modulus : ", a%b)
# // - Gives floor division
print("Floor Division : ", a//b)
# ** - Power of
print("Power of : ", a**b)

# Relational Operators
entryPrice= 150
exitPrice= 180
stopLoss = 120
# ==
print("== : ", entryPrice == exitPrice)
# !=
print("!= : ", entryPrice != exitPrice)
# >
print("> : ", entryPrice > exitPrice)
# <
print("< : ", entryPrice < exitPrice)
# >=
print(">= : ", entryPrice >= exitPrice)
# <=
print("<= : ", entryPrice <= exitPrice)

# Membership Operator:
print("I" in "India")
print("I" not in "India ")

# if-else
if(entryPrice > exitPrice):
    print("Entry is greater than exit")
else: print("Exit greater than Entry")

# if-elif-else

if entryPrice > exitPrice:
    print("entry greater than exit")
elif entryPrice > stopLoss:
    print("entry greater than stoploss")
else: ("exit greater than exit")

# math module
print("Square Root : ", math.sqrt(4))
print("Factorial : ", math.factorial(5))
print("Floor value i.e nearest lower value : ", math.floor(6.5))
print("Ceil value i.e. nearest higher value : ", math.ceil(6.5))
print("Trigonometric Functions sin : ", math.sin(math.radians(90)))

# keywords
print(keyword.kwlist)

# Random Module
print("Random Value : ", random.randint(1, 200))
print("Random Range : ", random.randrange(1, 100, 3))

# Shuffle a List
deck = [1, 2, 3, 4, 5, 6]
random.shuffle(deck)
print("Shuffled deck : ", deck)


initialPrice = 150;
volatility = 0.5
changeVolatility = random.choice([-volatility,volatility])
changeInPrice = initialPrice + (initialPrice * changeVolatility)
print("Change in Price : ", changeInPrice, " Date : ", datetime.datetime.today())

# While loop
currentPrice = 150
targetPrice = 155
while currentPrice < targetPrice:
    print("Target Price Greater")
    currentPrice+=1

# While loop with else(while else)
price = [110, 120, 130, 140, 100]
thresholdPrice = 145
index = 0

while index < len(price):
    if price[index] > thresholdPrice:
        print(f"Price breaches at {price[index]} threshold price at {index}")
        break
    index+=1
else: print("No Price breach")

# for loop

closingPrice = [110, 120, 130, 140, 100]
totalPrice = 0
for i in closingPrice:
    totalPrice+=i
avgClosingPrice = totalPrice / len(closingPrice)
print("Avg closing price : ", avgClosingPrice)

# String
s = "tradetalesstocktraders"
print("Index at 0 : ", s[0])
print("Last char at index : ", s[-1])
# Slicing String
print("Prints the whole string : ", s[:])
print("Prints the whole string : ", s[0:5])
# Step Size - String
print("Step Size : ", s[0:6:2])
# Reverse String
print("Reverse String : ", s[::-1])
print("Prints last four chars : ", s[-4:])
# Editing and deleting
# Strings are immutable cannot edit its value
# news = s + "byAvinash"
# print(news)

# Operators in String
s1 = "price"
s2 = "stoploss"

print("additional Operator : ", s1 + s2)
print("Multiplication : ", s1*5)

print("AND operator : ", s1 and s2)
print("OR operator : ", s1 or s2)
print("NOT operator : ", not s1)

for i in s1:
    print("Avinash")

print("Membership : ", "a" in s1)


# Commom Functions

name = "avinash kethumala"
print("len : ", len(name))
print("max : ", max(name))
print("min : ", min(name))
print("sorted : ", sorted(name))
print("Capitalize : ", name.capitalize())
print("Title : ", name.title())
print("Upper : ", name.upper())
print("Lower : ", name.lower())
print("Swap Case : ", name.swapcase())
print("Count : ", name.count("a"))
print("Indexxx : ", name.index("s"))
print("FIND : ", name.find("s"))
print("end with : ", name.endswith("s"))
print("start with : ", name.startswith("h"))

# Fromat
country1 = "India"
country2 = "America"
print("I am in {} and will visit {}".format(country1, country2))
print("I am in {1} and will visit {0}".format(country1, country2))

print("Is alpha numeric : ", country2.isalnum())
print("Is alpha  : ", country2.isalpha())
print("Is Digit  : ", country2.isdigit())
countries = country1 +" " + country2;
print(countries)
print("Split : ", countries.split())
print("Split : ", countries.split("m"))  #split based on char
print("replace : ", countries.replace("America", "Russia"))
country3 = "    India     "
country4 = "America    "
print("Strip- will trim spaces : ", country4.strip(), country3.strip())

