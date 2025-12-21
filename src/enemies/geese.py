import pygame
import random
from src.base_classes.effects import BleedEffect, StunEffect


class Goose(pygame.sprite.Sprite):
    def __init__(self, name, image_path, hoared_image_path, x, y, max_hp=50, money_reward=0):
        super().__init__()
        self.name = name
        self.max_hp = max_hp
        self.curr_hp = max_hp
        self.is_alive = True
        self.x = x
        self.y = y
        self.money_reward = money_reward
        
        self.normal_image = pygame.image.load(image_path).convert_alpha()
        self.hoared_image = pygame.image.load(hoared_image_path).convert_alpha()
        
        if self.normal_image is None:
            self.normal_image = pygame.Surface((80, 80))
            self.normal_image.fill((200, 200, 200))
            self.hoared_image = self.normal_image.copy()
        
        self.image = self.normal_image
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)
        self.is_selected = False

    def take_damage(self, damage):
        if not self.is_alive:
            return 0
        
        self.curr_hp = max(0, self.curr_hp - damage)
        if self.curr_hp == 0:
            self.is_alive = False
        return damage
    
    def heal(self, amount):
        old_hp = self.curr_hp
        self.curr_hp = min(self.max_hp, self.curr_hp + amount)
        return self.curr_hp - old_hp

    def attack(self, target):
        damage = random.randint(10, 20)
        return target.take_damage(damage)
    
    def set_selected(self, selected=True):
        self.is_selected = selected
        if selected:
            self.image = self.hoared_image
        else:
            self.image = self.normal_image


class ClassicGoose(Goose):
    def __init__(self, x, y):
        super().__init__(
            "Обычный гусь", 
            "data/images/geese/classic.png",
            "data/images/geese/classic_hoared.png",
            x, y, max_hp=150, money_reward=100
        )
        
    def attack(self, target):
        damage = random.randint(15, 25)
        return target.take_damage(damage)


class BigGoose(Goose):
    def __init__(self, x, y):
        super().__init__(
            "Большой гусь",
            "data/images/geese/big.png",
            "data/images/geese/big_hoared.png",
            x, y, max_hp=150, money_reward=150
        )
        
    def attack(self, target):
        damage = random.randint(25, 35)
        actual_damage = target.take_damage(damage)
        
        # 50% шанс оглушить цель
        if random.random() < 0.5:
            stun_effect = StunEffect(duration=1)
            target.add_effect(stun_effect)
        
        return actual_damage


class HealerGoose(Goose):
    def __init__(self, x, y):
        super().__init__(
            "Гусь-лекарь",
            "data/images/geese/healer.png",
            "data/images/geese/healer_hoared.png",
            x, y, max_hp=100, money_reward=80
        )
        
    def attack(self, target):
        damage = random.randint(10, 15)
        return target.take_damage(damage)
    
    def heal_allies(self, allies):
        heal_amount = 15
        for ally in allies:
            if ally.is_alive and ally != self:
                ally.heal(heal_amount)


class LondonGoose(Goose):
    def __init__(self, x, y):
        super().__init__(
            "Лондонский гусь",
            "data/images/geese/london.png",
            "data/images/geese/london_hoared.png",
            x, y, max_hp=120, money_reward=120
        )
        
    def attack(self, target):
        damage = random.randint(20, 30)
        actual_damage = target.take_damage(damage)
        if random.random() < 0.5:
            bleed_effect = BleedEffect(duration=2, damage_per_tick=5)
            target.add_effect(bleed_effect)
        
        return actual_damage


class NaziGoose(Goose):
    def __init__(self, x, y):
        super().__init__(
            "Нацистский гусь",
            "data/images/geese/nazi.png",
            "data/images/geese/nazi_hoared.png",
            x, y, max_hp=150, money_reward=150
        )
        
    def attack(self, target):
        damage = random.randint(30, 40)
        return target.take_damage(damage)


GOOSE_TYPES = [ClassicGoose, BigGoose, HealerGoose, LondonGoose, NaziGoose]


def create_random_goose(x, y):
    goose_class = random.choice(GOOSE_TYPES)
    return goose_class(x, y)
