import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS


class ActionSelectStage(Stage):
    def __init__(self, battle_scene):
        super().__init__()
        self.battle_scene = battle_scene
        self.selected_index = 0
        self.buttons = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.buttons.clear()
        
        actions = [
            "1. Атаковать",
            "2. Приёмы",
            "3. Инвентарь",
            "4. Отдать долг"
        ]
        
        for i, action in enumerate(actions):
            x = 0
            y = 490 + 55 * i
            button = Button(
                action,
                COLORS['white'],
                COLORS['dark_purple'],
                (x, y)
            )
            if i == self.selected_index:
                button.activate()
            self.buttons.append(button)
            self.all_sprites.add(button)

    def other_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                self.selected_index = (self.selected_index - 1) % len(self.buttons)
                self.update_buttons()
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.selected_index = (self.selected_index + 1) % len(self.buttons)
                self.update_buttons()
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                self.select_action()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.buttons):
                if button.is_hovered(mouse_pos):
                    self.selected_index = i
                    self.select_action()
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

    def select_action(self):
        if self.selected_index == 0:
            self.battle_scene.switch_to_target_select("attack")
        elif self.selected_index == 1:
            self.battle_scene.switch_to_ability_select()
        elif self.selected_index == 2:
            self.battle_scene.switch_to_inventory()
        elif self.selected_index == 3:
            self.battle_scene.switch_to_debt()

    def restart(self):
        self.selected_index = 0
        self.setup_ui()
