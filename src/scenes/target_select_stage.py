import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS


class TargetSelectStage(Stage):
    def __init__(self, battle_scene, action_type):
        super().__init__()
        self.battle_scene = battle_scene
        self.action_type = action_type
        self.selected_index = 0
        self.buttons = []
        self.targets = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.buttons.clear()
        self.targets.clear()
        
        window = Window((400, 300), (30, 30, 30), (50, 400))
        self.all_sprites.add(window)
        
        title_text = "Выберите цель:"
        title = Text(title_text, 35, COLORS['white'], (60, 410))
        self.all_sprites.add(title)
        
        self.targets = [g for g in self.battle_scene.geese if g.is_alive]
        
        y_start = 460
        for i, goose in enumerate(self.targets):
            button_text = f"{goose.name} (HP: {goose.curr_hp}/{goose.max_hp})"
            button = Button(
                button_text,
                COLORS['white'],
                COLORS['purple'],
                (60, y_start + i * 50)
            )
            if i == self.selected_index:
                button.activate()
            self.buttons.append(button)
            self.all_sprites.add(button)
        
        back_button = Button("Назад", COLORS['gray'], COLORS['light_gray'], (60, 650))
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
                self.select_target()
            elif event.key == pygame.K_ESCAPE:
                self.battle_scene.switch_to_action_select()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.buttons):
                if button.is_hovered(mouse_pos):
                    self.selected_index = i
                    self.select_target()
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
        
        for i, goose in enumerate(self.targets):
            if i == self.selected_index:
                goose.set_selected(True)
            else:
                goose.set_selected(False)

    def select_target(self):
        if self.selected_index == len(self.buttons) - 1:
            for goose in self.targets:
                goose.set_selected(False)
            self.battle_scene.switch_to_action_select()
            return
        
        if self.selected_index < len(self.targets):
            target = self.targets[self.selected_index]
            
            for goose in self.targets:
                goose.set_selected(False)
            
            if self.action_type == "attack":
                self.battle_scene.execute_attack(target)
            elif self.action_type == "ability":
                self.battle_scene.execute_ability(target)

    def restart(self):
        self.selected_index = 0
        self.setup_ui()
