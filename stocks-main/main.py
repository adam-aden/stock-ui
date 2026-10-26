print("welcome to stock")

class Stock:
    def __init__(self, name=None, volue=0):
        self.name = name
        self.volue = volue

    def add_item(self, name):
            self.name = name
            return self.name

    def add_volue(self, volue):
        self.volue = volue
        return self.volue

    def __str__(self):
        return f"{self.name} volue is {self.volue}"


class Inventory(Stock):
    def __init__(self):
        super().__init__()
        self.box = []

    def show(self):
        return f"{self.name} volue is {self.volue}"

    def save(self, filename):
        with open(filename, "w", encoding="utf-8")as f:
            for items in self.items:
                    f.write(items + "\n")

    def load(self, filename):
        self.items = []
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                items = line.rstrip("\n")
                indexvolue = items[1:]
                items = Stock(items, indexvolue)
                self.items.append(items)

stock = Inventory()

while True:
    print("1.add item 2.add volue 3.show 4.save 5.load 6.exit")
    x = input("type: ")

    if x == "1":
        y = input("enter name (item)")
        stock.add_item(y)
        print()

    if x == "2":
        y = input("enter volue")
        stock.add_volue(y)
        print()

    if x == "3":
        print(stock.show())
        print()

    if x == "4":
        stock.save("stock.txt")
        for items in self.items:
            print(stock.show())

    if x == "5":
        try:
            stock.load("stock.txt")
            print(stock.show())
        except FileNotFoundError:
            stock.save("stock.txt")

    if x == "6":
        break

