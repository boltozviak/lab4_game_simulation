import pygame

from src.entities.text import Text

from src.settings import COLORS

class Button(pygame.sprite.Sprite):

    def __init__(self, message: str, color: tuple[int] | str, active_color: tuple[int] | str, coord: tuple[int]):
        pygame.sprite.Sprite.__init__(self)

        self.message = message
        self.color = color
        self.active_color = active_color
        self.coord = coord

        self.deactivate()
        self.rect = self.image.get_rect()
        self.rect.topleft = coord


    def deactivate(self):
        """Создает кнопку с обычным цветом (неактивная)"""
        text = Text(self.message, 40, self.color)
        self.image = text.image


    def activate(self):
        """Создает кнопку с активным цветом (выбрана)"""
        text = Text(self.message, 40, self.active_color)
        self.image = text.image
