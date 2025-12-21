from src.base_classes.effects import Effect, EffectResult, create_effect


class StatusEffectDict:
    def __init__(self, owner_name):
        self._effects: dict[str, Effect] = {}
        self._owner_name = owner_name
    
    def __setitem__(self, key, value):
        if isinstance(key, Effect):
            effect = key
            effect_name = effect.name
        elif isinstance(value, Effect):
            effect = value
            effect_name = key
        elif isinstance(key, str) and isinstance(value, int):
            effect_name = key
            effect = create_effect(key, value)
        else:
            raise ValueError(
                f"Неверные параметры: key={key}, value={value}. "
                "Ожидается: effects['name'] = Effect или effects['name'] = duration"
            )
        
        self._effects[effect_name] = effect
    
    def __getitem__(self, effect_name):
        if effect_name not in self._effects:
            raise KeyError(f"Эффект '{effect_name}' не активен у {self._owner_name}")
        return self._effects[effect_name]
    
    def __delitem__(self, effect_name):
        if effect_name not in self._effects:
            raise KeyError(f"'{effect_name}' не найден у {self._owner_name}")
        del self._effects[effect_name]
    
    def __contains__(self, effect_name):
        return effect_name in self._effects
    
    def __len__(self):
        return len(self._effects)
    
    def __repr__(self):
        if not self._effects:
            return f"StatusEffectDict({self._owner_name}: нет эффектов)"
        effects_str = ", ".join([f"{k}:{v.duration}" for k, v in self._effects.items()])
        return f"StatusEffectDict({self._owner_name}: {effects_str})"
    
    def __iter__(self):
        return iter(self._effects)
    
    @property
    def count(self) -> int:
        return len(self._effects)
    
    @property
    def is_empty(self) -> bool:
        return len(self._effects) == 0
    
    @property
    def effect_names(self) -> list:
        return list(self._effects.keys())
    
    def items(self):
        return self._effects.items()
    
    def keys(self):
        return self._effects.keys()
    
    def values(self):
        return self._effects.values()
    
    def get(self, effect_name, default=None):
        return self._effects.get(effect_name, default)

    def add(self, effect: Effect) -> None:
        self[effect] = None

    def has(self, effect_name: str) -> bool:
        return effect_name in self
    
    def apply_all(self, character):
        total_damage = 0
        total_heal = 0
        expired = []
        
        for effect_name, effect in list(self._effects.items()):
            result = effect.apply(character)

            if isinstance(result, EffectResult):
                total_damage += result.damage
                total_heal += result.heal

            if effect.blocks_action():
                continue

            effect.tick()

            if effect.is_expired():
                expired.append(effect_name)
        
        for effect_name in expired:
            del self[effect_name]
        
        return total_damage, total_heal, expired
    
    def is_action_blocked(self) -> bool:
        for effect_name, effect in list(self._effects.items()):
            if not effect.blocks_action():
                continue

            effect.tick()
            if effect.is_expired():
                del self._effects[effect_name]
            return True
        return False
    
    def clear(self):
        self._effects.clear()
    
    def get_display_info(self) -> list:
        info = []
        for effect in self._effects.values():
            info.append({
                'name': effect.name,
                'display_name': effect.display_name,
                'duration': effect.duration
            })
        return info
    
    def add_stun(self, duration=1):
        self['stun'] = duration
    
    def add_bleed(self, duration=2, damage_per_tick=5):
        from src.base_classes.effects import BleedEffect
        self['bleed'] = BleedEffect(duration, damage_per_tick)
    
    def add_regeneration(self, duration=3, heal_per_tick=10):
        from src.base_classes.effects import RegenerationEffect
        self['regeneration'] = RegenerationEffect(duration, heal_per_tick)
