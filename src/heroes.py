from src.base_classes.character import Character
from src.base_classes.effects import RegenerationEffect
import random


class Gambler(Character):
    def __init__(self, name, image_path, hoared_image_path, beaten_image_path, x, y, max_hp=120, max_energy=60):
        super().__init__(name, image_path, hoared_image_path, beaten_image_path, x, y, max_hp, max_energy)

    def unique_ability(self, targets):
        energy_cost = 30
        if not self.use_energy(energy_cost):
            return False
        
        damage_per_enemy = 45
        total_damage = 0
        for target in targets:
            if target.is_alive:
                total_damage += target.take_damage(damage_per_enemy)
        return total_damage

    def attack(self, target):
        damage = random.randint(45, 55)
        return target.take_damage(damage)

    
class Priest(Character):
    def __init__(self, name, image_path, hoared_image_path, beaten_image_path, x, y, max_hp=100, max_energy=80):
        super().__init__(name, image_path, hoared_image_path, beaten_image_path, x, y, max_hp, max_energy)

    def unique_ability(self, targets):
        energy_cost = 35
        if not self.use_energy(energy_cost):
            return False
        heal_amount = 40
        total_healed = 0
        
        for target in targets:
            if target.is_alive:
                total_healed += target.heal(heal_amount)
                regen_effect = RegenerationEffect(duration=3, heal_per_tick=10)
                target.add_effect(regen_effect)
        
        return total_healed
    
    def attack(self, target):
        damage = random.randint(25, 45)
        return target.take_damage(damage)
