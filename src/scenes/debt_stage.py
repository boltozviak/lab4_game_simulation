import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS
from src.base_classes.team_resources import InventoryState


class DebtStage(Stage):
    def __init__(self, battle_scene):
        super().__init__()
        self.battle_scene = battle_scene
        self.selected_index = 0
        self.buttons = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.buttons.clear()
        
        window = Window((600, 400), (30, 30, 30), (350, 200))
        self.all_sprites.add(window)
        
        title = Text("Погашение долга", 40, COLORS['white'], (400, 220))
        self.all_sprites.add(title)
        
        inventory = InventoryState().inventory
        debt_info = [
            f"Долг: {inventory.current_debt} руб.",
            f"Баланс: {inventory.money} руб.",
            f"Необходимо: {max(0, inventory.current_debt - inventory.money)} руб."
        ]
        
        y_pos = 280
        for info in debt_info:
            text = Text(info, 30, COLORS['white'], (400, y_pos))
            self.all_sprites.add(text)
            y_pos += 40
        
        can_pay = inventory.money >= inventory.current_debt
        pay_button = Button(
            "Отдать долг",
            COLORS['green'] if can_pay else COLORS['gray'],
            COLORS['purple'],
            (400, 450)
        )
        pay_button.can_pay = can_pay
        if self.selected_index == 0:
            pay_button.activate()
        self.buttons.append(pay_button)
        self.all_sprites.add(pay_button)
        
        back_button = Button("Назад", COLORS['gray'], COLORS['light_gray'], (400, 510))
        if self.selected_index == 1:
            back_button.activate()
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
                self.select_option()
            elif event.key == pygame.K_ESCAPE:
                self.battle_scene.switch_to_action_select()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.buttons):
                if button.is_hovered(mouse_pos):
                    self.selected_index = i
                    self.select_option()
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

    def select_option(self):
        if self.selected_index == 0:
            if self.buttons[0].can_pay:
                inventory = InventoryState().inventory
                if inventory.pay_debt(inventory.current_debt):
                    self.battle_scene.win_game()
        elif self.selected_index == 1:
            self.battle_scene.switch_to_action_select()

    def restart(self):
        self.selected_index = 0
        self.setup_ui()
