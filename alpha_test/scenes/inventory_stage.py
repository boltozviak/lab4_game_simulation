import pygame


from src.base_classes.stage import Stage
from src.entities.window import Window
from src.settings import COLORS


class InventoryStage(Stage):
    def __init__(self):
        super().__init__()
        window = Window((500,500), COLORS["dark_purple"])
        window.rect.topleft = (50, 250)
        self.all_sprites.add(window)

    def other_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return True
        return False