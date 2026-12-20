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


sidebackground = tk.Frame(root, bg="#2B273D", width=360, height=700)
sidebackground.place(x=10, y=19)

ui_add_item = tk.Button(root, text="add item", bg="#B3A9AD", width=46, height=3)
ui_add_item.place(x=10, y=19)

ui_sell_off = tk.Button(root, text="sale off", bg="#B3A9AD", width=46, height=3)
ui_sell_off.place(x=10, y=75)

ui_add_stock = tk.Button(root, text="add stock", bg="#B3A9AD", width=46, height=3)
ui_add_stock.place(x=10, y=131)

ui_save = tk.Button(root, text="save", bg="#B3A9AD", width=46, height=3)
ui_save.place(x=10, y=187)

ui_load = tk.Button(root, text="load", bg="#B3A9AD", width=46, height=3)
ui_load.place(x=10, y=243)

ui_list_data = tk.Listbox(root, width=150, height=40)
ui_list_data.place(x=440, y=15)

ui_exit = tk.Button(root, text="exit", bg="#B3A9AD", width=46, height=3)
ui_exit.place(x=10, y=299)

root.mainloop()