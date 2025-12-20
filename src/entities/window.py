import pygame 


class Window(pygame.sprite.Sprite):
    def __init__(self, size: tuple[int, int]):
        super().__init__()

        self.image = pygame.Surface(size)
        self.rect = self.image.get_rect()
