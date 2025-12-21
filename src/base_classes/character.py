import pygame
from abc import ABC, abstractmethod
import random
from src.settings import SLOT_PRIZES
from src.base_classes.team_resources import InventoryState
from src.base_classes.effects import Effect
from src.base_classes.status_effects import StatusEffectDict


class Character(pygame.sprite.Sprite):
    def __init__(self, name, image_path, hoared_image_path, beaten_image_path, x, y, max_hp=100, max_energy=50):
        super().__init__()
        self.normal_image = pygame.image.load(image_path).convert_alpha()
        self.hoared_image = pygame.image.load(hoared_image_path).convert_alpha()
        self.beaten_image = pygame.image.load(beaten_image_path).convert_alpha()
        self.image = self.normal_image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.name = name
        self.is_selected = False
        self.max_hp = max_hp
        self.curr_hp = max_hp
        self.max_energy = max_energy
        self.curr_energy = max_energy

        self.active_effects = StatusEffectDict(owner_name=name)
        self.is_alive = True

    def take_damage(self, damage):
        if not self.is_alive:
            return 0
        
        self.curr_hp = max(0, self.curr_hp - damage)
        if self.curr_hp == 0:
            self.curr_energy = 0
            self.is_alive = False
            self.image = self.beaten_image

        return damage
    
    def heal(self, amount):
        if not self.is_alive:
            return 0
        old_hp = self.curr_hp
        self.curr_hp = min(self.max_hp, self.curr_hp + amount)
        return self.curr_hp - old_hp
    
    def use_energy(self, cost):
        if self.curr_energy >= cost:
            self.curr_energy -= cost
            return True
        return False
    
    def restore_energy(self, amount):
        self.curr_energy = min(self.max_energy, self.curr_energy + amount)
    
    def add_effect(self, effect: Effect):
        self.active_effects.add(effect)
    
    def has_effect(self, effect_name: str) -> bool:
        return self.active_effects.has(effect_name)
    
    def apply_effects(self):
        return self.active_effects.apply_all(self)
    
    def is_action_blocked(self) -> bool:
        return self.active_effects.is_action_blocked()
    
    def clear_effects(self):
        self.active_effects.clear()
    
    def revive(self):
        if self.is_alive:
            return False
        self.is_alive = True
        self.curr_hp = self.max_hp
        self.curr_energy = self.max_energy
        self.clear_effects()
        self.image = self.normal_image
        return True
    
    def spin_slots(self):
        energy_cost = 25
        if not self.use_energy(energy_cost):
            return False
        roll = random.random()
        if roll < 0.3:
            return "Ничего не выпало"
        elif 0.3 <= roll < 0.6:
            money_win = random.randint(30, 100)
            InventoryState().inventory.add_money(money_win)
            return f"Выигрыш: {money_win}"
        elif 0.6 <= roll:
            item = random.choice(SLOT_PRIZES)
            InventoryState().inventory.add_item(item)
            return f"Выигрыш: {item}"

    @abstractmethod
    def unique_ability(self, targets):
        pass

    def on_start(self):
        self.apply_effects()
        self.restore_energy(10)
    
    def set_selected(self, selected=True):
        self.is_selected = selected
        if not self.is_alive:
            self.image = self.beaten_image
        elif selected:
            self.image = self.hoared_image
        else:
            self.image = self.normal_image
