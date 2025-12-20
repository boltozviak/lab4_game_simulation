from src.base_classes.character import Character
import random


class Gambler(Character):
    def __init__(self, name, image_path, x, y, max_hp=120, max_energy=60):
        super().__init__(name, image_path, x, y, max_hp, max_energy)

    def unique_ability(self, targets):
        energy_cost = 30
        if not self.use_energy(energy_cost):
            return False
        
        damage_per_enemy = 45
        for targer in targets:
            targer.take_damage(damage_per_enemy)

    def attack(self, target):
        damage = random.randint(45, 55)
        target.take_damage(damage)

    
class Priest(Character):
    def __init__(self, name, image_path, x, y, max_hp=100, max_energy=80):
        super().__init__(name, image_path, x, y, max_hp, max_energy)

    def unique_ability(self, targets):
        energy_cost = 35
        if not self.use_energy(energy_cost):
            return False
        heal_amount = 40
        for target in targets:
            if target.is_alive:
                target.heal(heal_amount)
    
    def attack(self, target):
        damage = random.randint(25, 45)
        target.take_damage(damage)


