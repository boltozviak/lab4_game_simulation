import pygame
import sys
import random
from src.base_classes.scene import Scene
from src.settings import COLORS, GOOSE_POSITIONS, ITEM_EFFECTS, WINDOW_WIDTH, WINDOW_HEIGHT
from src.enemies.geese import create_random_goose, HealerGoose
from src.base_classes.team_resources import InventoryState
from src.entities.text import Text
from src.entities.window import Window

from src.scenes.action_select_stage import ActionSelectStage
from src.scenes.target_select_stage import TargetSelectStage
from src.scenes.ability_select_stage import AbilitySelectStage
from src.scenes.inventory_stage import InventoryStage
from src.scenes.debt_stage import DebtStage


class BattleScene(Scene):
    def __init__(self, heroes):
        super().__init__()
        self.heroes = heroes
        self.geese = []
        self.turn_counter = 0
        self.current_character_index = 0
        self.background = pygame.image.load("data/images/other/bg.png").convert()
        self.floor_image = pygame.image.load("data/images/other/floor.png").convert_alpha()

        # Иконки статус-эффектов (рисуем под HP/EN у героев)
        self._effect_icon_size = (26, 26)
        self._effect_icon_padding = 6
        self._effect_icons = {
            "bleed": pygame.transform.smoothscale(
                pygame.image.load("data/images/attacks/bleed.png").convert_alpha(),
                self._effect_icon_size,
            ),
            "regeneration": pygame.transform.smoothscale(
                pygame.image.load("data/images/attacks/heal.png").convert_alpha(),
                self._effect_icon_size,
            ),
            "stun": pygame.transform.smoothscale(
                pygame.image.load("data/images/attacks/stun.png").convert_alpha(),
                self._effect_icon_size,
            ),
        }

        # Бары HP/EN (рамка как "изображение", заполнение рисуем поверх)
        self._bar_size = (140, 12)
        self._bar_border_radius = 3
        self._bar_inner_padding = 2
        self._bar_bg_color = pygame.Color(25, 25, 25, 220)
        self._bar_border_color = pygame.Color(COLORS["white"])
        self._hp_bar_fill_color = pygame.Color(COLORS["red"])
        self._en_bar_fill_color = pygame.Color(COLORS["blue"])

        self._bar_frame_image = pygame.Surface(self._bar_size, pygame.SRCALPHA)
        self._bar_frame_image.fill((0, 0, 0, 0))
        pygame.draw.rect(
            self._bar_frame_image,
            self._bar_bg_color,
            self._bar_frame_image.get_rect(),
            border_radius=self._bar_border_radius,
        )
        pygame.draw.rect(
            self._bar_frame_image,
            self._bar_border_color,
            self._bar_frame_image.get_rect(),
            width=2,
            border_radius=self._bar_border_radius,
        )
        
        self.current_stage = None
        self.action_select_stage = ActionSelectStage(self)
        self.target_select_stage = None
        self.ability_select_stage = AbilitySelectStage(self)
        self.inventory_stage = InventoryStage(self)
        self.debt_stage = DebtStage(self)
        
        self.game_over = False
        self.victory = False
        self.selected_ability = None
        self.game_over_timer = 0
        self.action_delay = 0
        
        self.message_text = ""
        self.message_timer = 0
        
        self.action_delay = 0
        self.pending_action = None
        
        self.begin_battle()
        self.switch_action_select()

    def _render_bar(self, screen, x, y, fraction: float, fill_color: pygame.Color):
        """Рисует бар с рамкой и заполнением."""
        fraction = max(0.0, min(1.0, float(fraction)))

        # Рамка/фон как "изображение"
        screen.blit(self._bar_frame_image, (x, y))

        # Заполнение
        inner_x = x + self._bar_inner_padding
        inner_y = y + self._bar_inner_padding
        inner_w = self._bar_size[0] - 2 * self._bar_inner_padding
        inner_h = self._bar_size[1] - 2 * self._bar_inner_padding

        fill_w = int(inner_w * fraction)
        if fill_w <= 0:
            return

        pygame.draw.rect(
            screen,
            fill_color,
            pygame.Rect(inner_x, inner_y, fill_w, inner_h),
            border_radius=max(0, self._bar_border_radius - 1),
        )

    def _render_hero_effects(self, hero, screen):
        """Рисует активные эффекты героя под надписями HP/EN."""
        if not hero.is_alive:
            return

        effects_info = hero.active_effects.get_display_info()
        if not effects_info:
            return

        base_x = hero.rect.right + 10
        base_y = hero.rect.top + 88  # ниже строк HP/EN и баров

        shown = 0
        for effect in effects_info:
            effect_name = effect.get("name")
            if effect_name not in self._effect_icons:
                continue

            icon = self._effect_icons[effect_name]
            icon_x = base_x + shown * (self._effect_icon_size[0] + self._effect_icon_padding)
            icon_y = base_y
            screen.blit(icon, (icon_x, icon_y))

            # Длительность поверх иконки
            duration = effect.get("duration")
            if isinstance(duration, int) and duration > 0:
                duration_text = Text(str(duration), 16, COLORS["white"])
                duration_text.rect.center = (
                    icon_x + self._effect_icon_size[0] - 6,
                    icon_y + 8,
                )
                screen.blit(duration_text.image, duration_text.rect)

            shown += 1

    def begin_battle(self):
        self.spawn_goose()
        self.spawn_goose()
        for hero in self.heroes:
            hero.on_start()

    def spawn_goose(self):
        used_positions = [g.x for g in self.geese if g.is_alive]
        available_positions = [pos for pos in GOOSE_POSITIONS if pos[0] not in used_positions]
        
        if available_positions:
            pos = random.choice(available_positions)
            new_goose = create_random_goose(pos[0], pos[1])
            self.geese.append(new_goose)
            self.all_sprites.add(new_goose)
            self.show_message(f"Появился {new_goose.name}!")

    def get_current_character(self):
        return self.heroes[self.current_character_index]

    def next_character(self):
        self.heroes[self.current_character_index].set_selected(False)
        self.current_character_index += 1
        if self.current_character_index >= len(self.heroes):
            self.current_character_index = 0
            self.enemy_turn()
        elif not self.heroes[self.current_character_index].is_alive:
            self.next_character()
        else:
            self.switch_action_select()

    def enemy_turn(self):
        self.action_delay = 90
        self.pending_action = self.enemy_turn_internal
    def enemy_turn_internal(self):
        healers = [g for g in self.geese if isinstance(g, HealerGoose) and g.is_alive]
        for healer in healers:
            allies = [g for g in self.geese if g.is_alive]
            if len(allies) > 1:
                healer.heal_allies(allies)
                self.show_message(f"{healer.name} лечит союзников!")
        alive_geese = [g for g in self.geese if g.is_alive]
        self.process_goose_attacks(alive_geese, 0)
    
    def process_goose_attacks(self, geese_list, index):
        if index >= len(geese_list):
            self.finalize_enemy_turn()
            return
        goose = geese_list[index]
        alive_heroes = [h for h in self.heroes if h.is_alive]
        if alive_heroes:
            target = random.choice(alive_heroes)
            damage = goose.attack(target)
            self.show_message(f"{goose.name} атакует {target.name} и наносит {damage} урона!")
        self.action_delay = 90
        self.pending_action = lambda: self.process_goose_attacks(geese_list, index + 1)
    
    def finalize_enemy_turn(self):
        if not any(h.is_alive for h in self.heroes):
            self.game_over = True
            self.game_over_timer = 300
            self.show_message("Поражение! Все персонажи погибли.")
            return
        self.turn_counter += 1
        if self.turn_counter % 2 == 0:
            self.spawn_goose()
        for hero in self.heroes:
            if hero.is_alive:
                hero.on_start()
        self.action_delay = 60
        self.pending_action = self.switch_action_select

    def execute_attack(self, target):
        current_char = self.get_current_character()
        damage = current_char.attack(target)
        self.show_message(f"{current_char.name} атакует {target.name} и наносит {damage} урона!")
        if not target.is_alive:
            money = target.money_reward
            InventoryState().inventory.add_money(money)
            self.show_message(f"{target.name} повержен! +{money} руб.")
            self.geese.remove(target)
            self.all_sprites.remove(target)
        self.next_character()

    def execute_ability(self, target):
        current_char = self.get_current_character()
        
        alive_geese = [g for g in self.geese if g.is_alive]
        result = current_char.unique_ability(alive_geese)
        
        if result:
            self.show_message(f"{current_char.name} использует массовую атаку!")
            
            for goose in alive_geese[:]:
                if not goose.is_alive:
                    money = goose.money_reward
                    InventoryState().inventory.add_money(money)
                    self.show_message(f"{goose.name} повержен! +{money} руб.")
                    self.geese.remove(goose)
                    self.all_sprites.remove(goose)
        
        self.next_character()

    def execute_heal_ability(self):
        current_char = self.get_current_character()
        alive_heroes = [h for h in self.heroes if h.is_alive]
        result = current_char.unique_ability(alive_heroes)
        
        if result:
            self.show_message(f"{current_char.name} лечит союзников на {result} HP!")
        
        self.next_character()

    def execute_slots(self):
        current_char = self.get_current_character()
        result = current_char.spin_slots()
        
        if result:
            self.show_message(f"{current_char.name}: {result}")
        else:
            self.show_message(f"{current_char.name}: Недостаточно энергии!")
        
        self.next_character()

    def use_item(self, item_name):
        inventory = InventoryState().inventory
        
        if not inventory.use_item(item_name):
            self.show_message("Предмет недоступен!")
            return
        
        effect = ITEM_EFFECTS.get(item_name, {})
        current_char = self.get_current_character()
        
        if effect.get("type") == "heal":
            if not current_char.is_alive:
                self.show_message(f"{current_char.name} мертв! Используйте Кагор для воскрешения.")
                inventory.add_item(item_name)
                return
            healed = current_char.heal(effect["amount"])
            self.show_message(f"{current_char.name} восстановил {healed} HP!")
        elif effect.get("type") == "energy":
            if not current_char.is_alive:
                self.show_message(f"{current_char.name} мертв! Используйте Кагор для воскрешения.")
                inventory.add_item(item_name)
                return
            current_char.restore_energy(effect["amount"])
            self.show_message(f"{current_char.name} восстановил {effect['amount']} энергии!")
        elif effect.get("type") == "cleanse":
            if not current_char.is_alive:
                self.show_message(f"{current_char.name} мертв! Используйте Кагор для воскрешения.")
                inventory.add_item(item_name)
                return
            effects_count = len(current_char.active_effects)
            current_char.clear_effects()
            if effects_count > 0:
                self.show_message(f"{current_char.name} снял {effects_count} эффект(ов)!")
            else:
                self.show_message(f"{current_char.name} не имеет активных эффектов!")
        elif effect.get("type") == "resurrect":
            if current_char.is_alive:
                self.show_message(f"{current_char.name} уже жив!")
                inventory.add_item(item_name)
                return
            current_char.curr_hp = current_char.max_hp
            current_char.curr_energy = current_char.max_energy
            current_char.is_alive = True
            current_char.image = current_char.normal_image
            self.show_message(f"{current_char.name} воскрешён с полным здоровьем и энергией!")
        
        self.next_character()

    def show_message(self, message):
        self.message_text = message
        self.message_timer = 180

    def switch_action_select(self):
        for goose in self.geese:
            goose.set_selected(False)
        
        alive_geese = [g for g in self.geese if g.is_alive]
        if not alive_geese:
            self.show_message("На поле нет врагов! Герои восстанавливают здоровье.")
            for hero in self.heroes:
                if hero.is_alive:
                    healed = hero.heal(30)
                    if healed > 0:
                        self.show_message(f"{hero.name} восстановил {healed} HP!")
            self.action_delay = 120
            self.pending_action = self.skip_to_enemy_turn
            return
        
        current_char = self.get_current_character()
        current_char.set_selected(True)
        
        if current_char.is_action_blocked():
            self.show_message(f"{current_char.name} оглушён и пропускает ход!")
            self.action_delay = 90
            self.pending_action = self.next_character
            return
        
        self.action_select_stage.restart()
        self.current_stage = self.action_select_stage
    
    def skip_to_enemy_turn(self):
        self.current_character_index = 0
        self.enemy_turn()

    def switch_to_target_select(self, action_type):
        self.target_select_stage = TargetSelectStage(self, action_type)
        self.current_stage = self.target_select_stage

    def switch_to_ability_select(self):
        self.ability_select_stage.restart()
        self.current_stage = self.ability_select_stage

    def switch_to_inventory(self):
        self.inventory_stage.restart()
        self.current_stage = self.inventory_stage

    def switch_to_debt(self):
        self.debt_stage.restart()
        self.current_stage = self.debt_stage

    def win_game(self):
        self.victory = True
        self.game_over = True
        self.game_over_timer = 300
        self.show_message("Победа! Долг погашен!")

    def other_events(self, event):
        if self.action_delay > 0:
            return
        if self.current_stage:
            self.current_stage.other_events(event)

    def update(self):
        if self.message_timer > 0:
            self.message_timer -= 1
        
        if self.action_delay > 0:
            self.action_delay -= 1
            if self.action_delay == 0 and self.pending_action:
                action = self.pending_action
                self.pending_action = None
                action()
        
        if self.game_over and self.game_over_timer > 0:
            self.game_over_timer -= 1
            if self.game_over_timer == 0:
                pygame.quit()
                sys.exit()

    def render(self, screen):
        if self.background:
            screen.blit(self.background, (0, 0))
        else:
            screen.fill((40, 40, 60))
        
        for hero in self.heroes:
            screen.blit(hero.image, hero.rect)
            
            hp_text = Text(f"HP: {hero.curr_hp}/{hero.max_hp}", 20, COLORS['white'])
            hp_text.rect.topleft = (hero.rect.right + 10, hero.rect.top + 20)
            screen.blit(hp_text.image, hp_text.rect)

            # HP бар
            hp_fraction = (hero.curr_hp / hero.max_hp) if hero.max_hp else 0
            self._render_bar(
                screen,
                hero.rect.right + 10,
                hero.rect.top + 42,
                hp_fraction,
                self._hp_bar_fill_color,
            )
            
            energy_text = Text(f"EN: {hero.curr_energy}/{hero.max_energy}", 20, COLORS['blue'])
            energy_text.rect.topleft = (hero.rect.right + 10, hero.rect.top + 58)
            screen.blit(energy_text.image, energy_text.rect)

            # EN бар
            en_fraction = (hero.curr_energy / hero.max_energy) if hero.max_energy else 0
            self._render_bar(
                screen,
                hero.rect.right + 10,
                hero.rect.top + 80,
                en_fraction,
                self._en_bar_fill_color,
            )

            self._render_hero_effects(hero, screen)
        
        for goose in self.geese:
            if goose.is_alive:
                floor_rect = self.floor_image.get_rect()
                floor_rect.midbottom = (goose.rect.centerx, goose.rect.bottom + 10)
                screen.blit(self.floor_image, floor_rect)
                
                screen.blit(goose.image, goose.rect)
                
                hp_text = Text(f"{goose.curr_hp}/{goose.max_hp}", 18, COLORS['white'])
                hp_text.rect.topleft = (goose.rect.x, goose.rect.y - 25)
                screen.blit(hp_text.image, hp_text.rect)
        
        if self.current_stage:
            self.current_stage.render(screen)
        
        self.action_select_stage.all_sprites.draw(screen)
        
        if self.message_timer > 0:
            msg_window = Window((WINDOW_WIDTH, 80), (0, 0, 0), (0, 0))
            screen.blit(msg_window.image, msg_window.rect)
            
            msg = Text(self.message_text, 25, COLORS['white'], (60, 30))
            screen.blit(msg.image, msg.rect)
        
        if self.game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
            overlay.set_alpha(200)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            if self.victory:
                result_text = Text("ПОБЕДА!", 80, COLORS['green'])
            else:
                result_text = Text("ПОРАЖЕНИЕ", 80, COLORS['red'])
            
            result_text.rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            screen.blit(result_text.image, result_text.rect)
