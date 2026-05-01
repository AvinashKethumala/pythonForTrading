# create file

file = open("trades.csv ", "w")
file.write("first file created with python")
file.close()
file = open("trades.csv ", "r")
print(file.read())
file.close()

file = open("trades.csv ", "w")
multipleLines = ["writing first line", "\nwriting second line"]
file.writelines(multipleLines)
file.close()

file = open("trades.csv ", "r")
# print(file.readline())          #prints first line
# print(file.readlines())         #prints List

while True:
    data = file.readline()
    if data == '':
        break
    else:
        print(data, end = '')
file.close()

with open("trades.csv", "w") as file:       #with keyword no need to use close() function after read / write
    file.write("Avinash Yadav")

with open("trades.csv", "a") as file:
    file.write(" Kethumala")