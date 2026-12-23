print("welcome to stock")
import tkinter as tk
root = tk.Tk()
root.title("app")

class Stock:
    def __init__(self, name=None, value=0):
        self.name = name
        self.value = value

    def __str__(self):
        return f"{self.name} value is {self.value}"

class Inventory(Stock):
    def __init__(self):
        super().__init__()
        self.box = []

    def add_stock(self, name, value):
        self.box.append(f"item {name}, value is: {value}")

    def sale_off(self, name, value):
        found = False
        for i in range(len(self.box)):
            if f"item {name}" in self.box[i]:
                part = self.box[i].split(", value is: ")
                current_value = int(part[1])

                answer = current_value - int(value)
                self.box[i] = f"item {name}, value is: {answer}"
                return f"{name} left is: {answer}"
        return f"{name} not found"

    def full_up(self,name, add):
        found = False
        for i in range(len(self.box)):
            if f"item {name}" in self.box[i]:
                part = self.box[i].split(", value is: ")
                current_value = int(part[1])

                answer = current_value + int(add)
                self.box[i] = f"item {name}, value is: {answer}"
                return f"{name} left is: {answer}"
        return f"{name} not found"

    def show(self):
        return "\n".join(self.box)
    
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

isexit = False

def control(x):
    while True:
        if x == "1":
            global isexit
            if isexit:
                ui_add_item2.pack_forget()
                ui_add_item2.config(text="add stock")
                isexit = False
            else:
                ui_add_item2.pack(padx=10, pady=5)
                ui_add_item2.config()
                isexit = True
                
                
            

        if x == "2":
            y = input("enter name (item)")
            x = input("enter how many you sale off")
            print(stock.sale_off(y, x))
            print()

        if x == "3":
            y = input("enter name(item)")
            x = input("how many you want to add")
            print(stock.full_up(y, x))
            print()

        if x == "4":
            print(stock.show())
            print()

        if x == "5":
            stock.save("stock.txt")
            print(stock.show())

        if x == "6":
            try:
                stock.load("stock.txt")
                print(stock.show())

            except FileNotFoundError:
                print("file not found")

        if x == "7":
            break 


sidebackground = tk.Frame(root, bg="#2B273D", width=360, height=700)
sidebackground.pack(anchor="w", padx= 10, pady=5)

ui_add_item2 = tk.Frame(root, bg="#434533", width=200, height=630)

ui_add_item = tk.Button(sidebackground, text="add item",
                        bg="#B3A9AD", width=46, height=3, command=lambda :control(1))
ui_add_item.pack(anchor="w", padx=10, pady=5)

ui_sell_off = tk.Button(sidebackground, text="sale off", bg="#B3A9AD", width=46, height=3)
ui_sell_off.pack(anchor="w", padx=10, pady=5)

ui_add_stock = tk.Button(sidebackground, text="add stock", bg="#B3A9AD", width=46, height=3)
ui_add_stock.pack(anchor="w", padx=10, pady=5)

ui_save = tk.Button(sidebackground, text="save", bg="#B3A9AD", width=46, height=3)
ui_save.pack(anchor="w", padx=10, pady=5)

ui_load = tk.Button(sidebackground, text="load", bg="#B3A9AD", width=46, height=3)
ui_load.pack(anchor="w", padx=10, pady=5)

ui_list_data = tk.Listbox(root, width=150, height=40)
ui_list_data.pack(side="right", fill="both", expand=True, padx=10, pady=15)

ui_exit = tk.Button(sidebackground, text="exit", bg="#B3A9AD", width=46, height=3)
ui_exit.pack(anchor="w", padx=10, pady=5)



root.mainloop()
