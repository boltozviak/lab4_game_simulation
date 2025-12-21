import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS, ABILITY_IMAGES
from src.heroes import Gambler, Priest


class AbilitySelectStage(Stage):
    def __init__(self, battle_scene):
        super().__init__()
        self.battle_scene = battle_scene
        self.selected_index = 0
        self.ability_buttons = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.ability_buttons.clear()
        
        window = Window((937, 227), (30, 30, 30), (345, 493))
        self.all_sprites.add(window)
        
        current_char = self.battle_scene.get_current_character()
        
        abilities = []
        
        if isinstance(current_char, Gambler):
            abilities.append({
                "name": "Вертушка",
                "type": "unique",
                "cost": 30,
                "image_key": "unique_gambler"
            })
        elif isinstance(current_char, Priest):
            abilities.append({
                "name": "Массовое лечение",
                "type": "unique",
                "cost": 35,
                "image_key": "unique_priest"
            })
        
        abilities.append({
            "name": "Крутить слоты",
            "type": "slots",
            "cost": 25,
            "image_key": "slots"
        })
        
        button_width = 200
        button_height = 200
        spacing = 32
        start_x = 351 + 32
        start_y = 498 + 11
        
        for i, ability in enumerate(abilities):
            x = start_x + i * (button_width + spacing)
            y = start_y
            
            can_use = current_char.curr_energy >= ability["cost"]
            
            ability_button = AbilityButton(
                ability["name"],
                ability["cost"],
                can_use,
                ABILITY_IMAGES.get(ability["image_key"]),
                (x, y),
                (button_width, button_height),
                ability["type"]
            )
            
            if i == self.selected_index:
                ability_button.set_selected(True)
            
            self.ability_buttons.append(ability_button)
            self.all_sprites.add(ability_button)

    def other_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.selected_index = (self.selected_index - 1) % len(self.ability_buttons)
                self.update_buttons()
            elif event.key == pygame.K_RIGHT:
                self.selected_index = (self.selected_index + 1) % len(self.ability_buttons)
                self.update_buttons()
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                self.select_ability()
            elif event.key == pygame.K_ESCAPE:
                self.battle_scene.switch_to_action_select()

    def update_buttons(self):
        for i, button in enumerate(self.ability_buttons):
            if i == self.selected_index:
                button.set_selected(True)
            else:
                button.set_selected(False)

    def select_ability(self):
        if self.selected_index >= len(self.ability_buttons):
            return
        
        button = self.ability_buttons[self.selected_index]
        
        if not button.can_use:
            self.battle_scene.show_message("Недостаточно энергии!")
            return
        
        current_char = self.battle_scene.get_current_character()
        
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


class AbilityButton(pygame.sprite.Sprite):
    def __init__(self, name, cost, can_use, image_path, position, size, ability_type):
        super().__init__()
        self.name = name
        self.cost = cost
        self.can_use = can_use
        self.size = size
        self.position = position
        self.is_selected_flag = False
        self.ability_type = ability_type
        self.image = pygame.Surface(size)
        self.rect = self.image.get_rect(topleft=position)

        self.ability_image = pygame.image.load(image_path).convert_alpha()
        self.ability_image = pygame.transform.scale(self.ability_image, (int(size[0] * 0.6), int(size[1] * 0.6)))
        self.font = pygame.font.Font(None, 28)
        
        self.render()

    def render(self):
        if self.is_selected_flag:
            self.image.fill(pygame.Color(COLORS['dark_purple']))
        else:
            self.image.fill(pygame.Color(COLORS['purple']) if self.can_use else pygame.Color(COLORS['gray']))
        
        pygame.draw.rect(self.image, pygame.Color(COLORS['white']), self.image.get_rect(), 2)
        
        if self.ability_image:
            img_rect = self.ability_image.get_rect(center=(self.size[0] // 2, self.size[1] // 2 - 20))
            self.image.blit(self.ability_image, img_rect)
        
        cost_text = self.font.render(f"{self.cost} EN", True, pygame.Color(COLORS['white']))
        cost_rect = cost_text.get_rect(center=(self.size[0] // 2, self.size[1] - 30))
        self.image.blit(cost_text, cost_rect)

    def set_selected(self, selected):
        self.is_selected_flag = selected
        self.render()

    def is_hovered(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)
