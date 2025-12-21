import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS, ITEM_EFFECTS
from src.base_classes.team_resources import InventoryState


class InventoryStage(Stage):
    def __init__(self, battle_scene):
        super().__init__()
        self.battle_scene = battle_scene
        self.selected_index = 0
        self.buttons = []
        self.items = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.buttons.clear()
        self.items.clear()
        
        window = Window((500, 400), (30, 30, 30), (50, 350))
        self.all_sprites.add(window)
        
        title = Text("Инвентарь:", 35, COLORS['white'], (60, 360))
        self.all_sprites.add(title)
        
        inventory = InventoryState().inventory
        
        y_start = 410
        for item, count in inventory.inventory.items():
            if count > 0:
                self.items.append(item)
                button_text = f"{item} x{count}"
                button = Button(
                    button_text,
                    COLORS['white'],
                    COLORS['purple'],
                    (60, y_start + len(self.buttons) * 50)
                )
                button.item_name = item
                if len(self.buttons) == self.selected_index:
                    button.activate()
                self.buttons.append(button)
                self.all_sprites.add(button)
        
        if not self.items:
            empty_text = Text("Инвентарь пуст", 30, COLORS['gray'], (60, 450))
            self.all_sprites.add(empty_text)
        
        back_button = Button("Назад", COLORS['gray'], COLORS['light_gray'], (60, 650))
        back_button.item_name = None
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
                self.select_item()
            elif event.key == pygame.K_ESCAPE:
                self.battle_scene.switch_to_action_select()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.buttons):
                if button.is_hovered(mouse_pos):
                    self.selected_index = i
                    self.select_item()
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

    def select_item(self):
        if self.selected_index >= len(self.buttons):
            return
        
        button = self.buttons[self.selected_index]
        
        if button.item_name is None:
            self.battle_scene.switch_to_action_select()
            return
        
        self.battle_scene.use_item(button.item_name)

    def restart(self):
        self.selected_index = 0
        self.setup_ui()
