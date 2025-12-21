import pygame

class Text(pygame.sprite.Sprite):
    def __init__(self, message, size, color):
        super().__init__()
        self.font = pygame.font.Font("data/fonts/BLAGOVEST.ttf", size)
        self.image = self.font.render(message, True, color)
        self.rect = self.image.get_rect()
