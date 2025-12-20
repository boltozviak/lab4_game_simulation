class Inventory:
    def __init__(self, initial_debt = 1000):
        self.inventory = {}
        self.money = 0
        self.initial_debt = initial_debt
        self.current_debt = initial_debt

    #Для общего долга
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
    
    #Управление инвентарём
    def add_item(self, item):
        self.inventory[item] += 1
    
    def use_item(self, item):
        if self.inventory[item] == 0:
            return False
        self.inventory[item] -= 1
        return True
    
    def get_item_count(self, item):
        return self.inventory[item]
    