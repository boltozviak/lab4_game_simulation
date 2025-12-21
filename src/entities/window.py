import pygame


class Window(pygame.sprite.Sprite):
    def __init__(self, size: tuple[int, int], color=(50, 50, 50), coord=(0, 0)):
        super().__init__()
        self.image = pygame.Surface(size)
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = coord
