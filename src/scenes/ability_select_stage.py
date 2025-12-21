import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS
from src.heroes import Gambler, Priest


class AbilitySelectStage(Stage):
    def __init__(self, battle_scene):
        super().__init__()
        self.battle_scene = battle_scene
        self.selected_index = 0
        self.buttons = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.buttons.clear()
        
        window = Window((500, 300), (30, 30, 30), (50, 400))
        self.all_sprites.add(window)
        
        current_char = self.battle_scene.get_current_character()
        
        title = Text("Выберите приём:", 35, COLORS['white'], (60, 410))
        self.all_sprites.add(title)
        
        abilities = []
        
        if isinstance(current_char, Gambler):
            abilities.append(("Массовая атака (30 энергии)", "unique", 30))
        elif isinstance(current_char, Priest):
            abilities.append(("Групповое лечение (35 энергии)", "unique", 35))
        
        abilities.append(("Крутить слоты (25 энергии)", "slots", 25))
        
        y_start = 460
        for i, (name, ability_type, cost) in enumerate(abilities):
            color = COLORS['white'] if current_char.curr_energy >= cost else COLORS['gray']
            button = Button(
                name,
                color,
                COLORS['purple'],
                (60, y_start + i * 50)
            )
            button.ability_type = ability_type
            button.cost = cost
            if i == self.selected_index:
                button.activate()
            self.buttons.append(button)
            self.all_sprites.add(button)
        
        back_button = Button("Назад", COLORS['gray'], COLORS['light_gray'], (60, 650))
        back_button.ability_type = "back"
        back_button.cost = 0
        self.buttons.append(back_button)
        self.all_sprites.add(back_button)

    def other_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                self.selected_index = (self.selected_index - 1) % len(self.buttons)
                self.update_buttons()
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.selected_index = (self.selected_index + 1) % len(self.buttons)
                self.update_buttons()
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                self.select_ability()
            elif event.key == pygame.K_ESCAPE:
                self.battle_scene.switch_to_action_select()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.buttons):
                if button.is_hovered(mouse_pos):
                    self.selected_index = i
                    self.select_ability()
                    break
        elif event.type == pygame.MOUSEMOTION:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.buttons):
                if button.is_hovered(mouse_pos) and self.selected_index != i:
                    self.selected_index = i
                    self.update_buttons()
                    break

    def update_buttons(self):
        for i, button in enumerate(self.buttons):
            if i == self.selected_index:
                button.activate()
            else:
                button.deactivate()

    def select_ability(self):
        button = self.buttons[self.selected_index]
        
        if button.ability_type == "back":
            self.battle_scene.switch_to_action_select()
            return
        
        current_char = self.battle_scene.get_current_character()
        
        if current_char.curr_energy < button.cost:
            return
        
        if button.ability_type == "unique":
            self.battle_scene.selected_ability = "unique"
            if isinstance(current_char, Priest):
                self.battle_scene.execute_heal_ability()
            else:
                self.battle_scene.switch_to_target_select("ability")
        elif button.ability_type == "slots":
            self.battle_scene.execute_slots()

    def restart(self):
        self.selected_index = 0
        self.setup_ui()
