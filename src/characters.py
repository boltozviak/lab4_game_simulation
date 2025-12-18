from src.settings import *


class Character(pygame.sprite.Sprite):
    def __init__(self, name, surf, x, y):
        super().__init__()
        self.image = surf
        self.rect = self.image.get_frect(bottomleft = (x, y))
        self.name = name
