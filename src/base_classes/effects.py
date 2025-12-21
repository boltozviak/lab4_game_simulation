from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class EffectResult:
    damage: int = 0
    heal: int = 0


class Effect(ABC):
    def __init__(self, duration):
        self.duration = duration
        self.initial_duration = duration
    
    @property
    @abstractmethod
    def name(self):
        ...
    
    @property
    @abstractmethod
    def display_name(self):
        ...
    
    @abstractmethod
    def apply(self, character):
        ...
    
    def tick(self):
        self.duration -= 1
    
    def is_expired(self):
        return self.duration <= 0
    
    def blocks_action(self):
        return False


class StunEffect(Effect):
    def __init__(self, duration=1):
        super().__init__(duration)
    
    @property
    def name(self):
        return "stun"
    
    @property
    def display_name(self):
        return "Оглушение"
    
    def apply(self, character):
        return None
    
    def blocks_action(self):
        return True


class BleedEffect(Effect):
    def __init__(self, duration, damage_per_tick=5):
        super().__init__(duration)
        self.damage_per_tick = damage_per_tick
    
    @property
    def name(self):
        return "bleed"
    
    @property
    def display_name(self):
        return f"Кровотечение"
    
    def apply(self, character):
        actual_damage = character.take_damage(self.damage_per_tick)
        return EffectResult(damage=actual_damage)


class RegenerationEffect(Effect):
    def __init__(self, duration, heal_per_tick=10):
        super().__init__(duration)
        self.heal_per_tick = heal_per_tick
    
    @property
    def name(self):
        return "regeneration"
    
    @property
    def display_name(self):
        return f"Регенерация"
    
    def apply(self, character):
        actual_heal = character.heal(self.heal_per_tick)
        return EffectResult(heal=actual_heal)

def create_effect(effect_type, duration, **kwargs):
    effect_classes = {
        'stun': StunEffect,
        'bleed': BleedEffect,
        'regeneration': RegenerationEffect
    }
    if effect_type not in effect_classes:
        raise ValueError(f"Неизвестный тип эффекта: {effect_type}")
    effect_class = effect_classes[effect_type]

    if effect_type == 'stun':
        return effect_class(duration)
    else:
        return effect_class(duration, **kwargs)

