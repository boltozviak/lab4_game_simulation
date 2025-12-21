import pygame
from src.base_classes.stage import Stage
from src.entities.button import Button
from src.entities.text import Text
from src.entities.window import Window
from src.settings import COLORS, ITEM_EFFECTS, SLOT_PRIZES, ITEM_IMAGES
from src.base_classes.team_resources import InventoryState


class InventoryStage(Stage):
    def __init__(self, battle_scene):
        super().__init__()
        self.battle_scene = battle_scene
        self.selected_index = 0
        self.item_buttons = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.item_buttons.clear()
        
        window = Window((937, 227), (30, 30, 30), (345, 493))
        self.all_sprites.add(window)
        
        inventory = InventoryState().inventory
        
        button_width = 200
        button_height = 200
        spacing = 32
        start_x = 351 + 32
        start_y = 498 + 11
        
        for i, item_name in enumerate(SLOT_PRIZES):
            count = inventory.inventory.get(item_name, 0)
            
            x = start_x + i * (button_width + spacing)
            y = start_y
            
            item_button = ItemButton(
                item_name,
                count,
                ITEM_IMAGES.get(item_name),
                (x, y),
                (button_width, button_height)
            )
            
            if i == self.selected_index:
                item_button.set_selected(True)
            
            self.item_buttons.append(item_button)
            self.all_sprites.add(item_button)

    def other_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.selected_index = (self.selected_index - 1) % len(self.item_buttons)
                self.update_buttons()
            elif event.key == pygame.K_RIGHT:
                self.selected_index = (self.selected_index + 1) % len(self.item_buttons)
                self.update_buttons()
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                self.select_item()
            elif event.key == pygame.K_ESCAPE:
                self.battle_scene.switch_to_action_select()

    def update_buttons(self):
        for i, button in enumerate(self.item_buttons):
            if i == self.selected_index:
                button.set_selected(True)
            else:
                button.set_selected(False)

    def select_item(self):
        if self.selected_index >= len(self.item_buttons):
            return
        
        button = self.item_buttons[self.selected_index]
        
        if button.count > 0:
            self.battle_scene.use_item(button.item_name)
        else:
            self.battle_scene.show_message(f"У вас нет {button.item_name}!")

    def restart(self):
        self.selected_index = 0
        self.setup_ui()


class ItemButton(pygame.sprite.Sprite):
    def __init__(self, item_name, count, image_path, position, size):
        super().__init__()
        self.item_name = item_name
        self.count = count
        self.size = size
        self.position = position
        self.is_selected_flag = False
        
        self.image = pygame.Surface(size)
        self.rect = self.image.get_rect(topleft=position)
        
        try:
            self.item_image = pygame.image.load(image_path).convert_alpha()
            self.item_image = pygame.transform.scale(self.item_image, (int(size[0] * 0.6), int(size[1] * 0.6)))
        except:
            self.item_image = None
        
        self.font = pygame.font.Font(None, 36)
        
        self.render()

    def render(self):
        if self.is_selected_flag:
            self.image.fill(pygame.Color(COLORS['dark_purple']))
        else:
            self.image.fill(pygame.Color(COLORS['purple']))
        
        pygame.draw.rect(self.image, pygame.Color(COLORS['white']), self.image.get_rect(), 2)
        
        if self.item_image:
            img_rect = self.item_image.get_rect(center=(self.size[0] // 2, self.size[1] // 2 - 20))
            self.image.blit(self.item_image, img_rect)
        
        count_text = self.font.render(f"x{self.count}", True, pygame.Color(COLORS['white']))
        count_rect = count_text.get_rect(center=(self.size[0] // 2, self.size[1] - 30))
        self.image.blit(count_text, count_rect)

    def set_selected(self, selected):
        self.is_selected_flag = selected
        self.render()

    def is_hovered(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)
