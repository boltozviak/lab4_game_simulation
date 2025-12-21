from src.settings import SLOT_PRIZES


class Inventory:
    def __init__(self, initial_debt=1000):
        self.inventory = {item: 1 for item in SLOT_PRIZES}
        self.money = 1000
        self.initial_debt = initial_debt
        self.current_debt = initial_debt

    def add_money(self, amount):
        self.money += amount
        return self.money
    
    def pay_debt(self, amount):
        if amount <= 0 or self.money < amount:
            return False
        
        payment = min(amount, self.current_debt)
        self.money -= payment
        self.current_debt -= payment
        return True
    
    def debt_paid(self):
        return self.current_debt <= 0
    
    def add_item(self, item):
        if item in self.inventory:
            self.inventory[item] += 1
        else:
            self.inventory[item] = 1
    
    def use_item(self, item):
        if item not in self.inventory or self.inventory[item] == 0:
            return False
        self.inventory[item] -= 1
        return True
    
    def get_item_count(self, item):
        return self.inventory.get(item, 0)
    
#попытка сделать "синглтон", т.к. инвентарь общий для всех героев
class InventoryState:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.inventory = Inventory(initial_debt=1000)
        return cls._instance
