print("welcome to stock")

class Stock:
    def __init__(self, name, volue):
        self.name = name
        self.volue = volue

    def add_item(self, add):
        self.name = self.name + add

    def add_volue(self)

    def show(self):
        return f"{self.name} volue is {self.volue}"

stock = Stock()

while True:
    print("1.add item 2.show")
    x = input("(type)")

    if x == "1":
        