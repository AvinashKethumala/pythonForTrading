class Human:            #Human is a class, avinash is an abject
    hands = 2           #hands, legs, eyes are variables(attirbutes)
    legs = 2            #walk, vision are functions(methods when inside class)
    eyes = 2

    def walk(self):
        print("legs can walk")

    def vision(self):
        print("eyes can see")

avinash = Human()

avinash.walk()
avinash.vision()