print("welcome to stock")

class Stock:
    def __init__(self, name=None, volue=0):
        self.name = name
        self.volue = volue

    def __str__(self):
        return f"{self.name} volue is {self.volue}"

class Inventory(Stock):
    def __init__(self):
        super().__init__()
        self.box = []

    def add_stock(self, name, volue):
        self.box.append((f"item {name}, volue is: {volue}"))

    #def sale_off(self)

    def show(self):
        return "\n".join(self.box) if self.box else "No item"

    def save(self, filename):
        with open(filename, "w", encoding="utf-8")as f:
            for item in self.box:
                    f.write(item + "\n")

    def load(self, filename):
        self.box = []
        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    self.box.append(line.rstrip("\n"))
        except FileNotFoundError:
            self.box = []

stock = Inventory()

while True:
    print("1.add item 2.show 3.save 4.load 5.exit")
    x = input("type: ")

    if x == "1":
        y = input("enter name (item)")
        x = input("enter volue")
        stock.add_stock(y, x)
        print()

    if x == "2":
        print(stock.show())
        print()

    if x == "3":
        stock.save("stock.txt")
        print(stock.show())

    if x == "4":
        try:
            stock.load("stock.txt")
            print(stock.show())

        except FileNotFoundError:
            print("file not found")

    if x == "5":
        break

