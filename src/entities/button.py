import pygame
from src.entities.text import Text


class Button(pygame.sprite.Sprite):
    def __init__(self, message: str, color: tuple[int] | str, active_color: tuple[int] | str, coord: tuple[int]):
        pygame.sprite.Sprite.__init__(self)

        self.message = message
        self.color = color
        self.active_color = active_color
        self.coord = coord
        self.is_active = False

        self.deactivate()
        self.rect = self.image.get_rect()
        self.rect.topleft = coord

    def deactivate(self):
        text = Text(self.message, 40, self.color)
        self.image = text.image
        self.is_active = False

    def activate(self):
        text = Text(self.message, 40, self.active_color)
        self.image = text.image
        self.is_active = True
    
    def is_hovered(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)
