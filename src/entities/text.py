import pygame


class Text(pygame.sprite.Sprite):
    def __init__(self, message, size, color, coord=(0, 0)):
        super().__init__()
        try:
            self.font = pygame.font.Font("data/fonts/BLAGOVEST.ttf", size)
        except:
            self.font = pygame.font.Font(None, size)
        self.image = self.font.render(message, True, color)
        self.rect = self.image.get_rect()
        self.rect.topleft = coord
