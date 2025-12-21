import pygame


class Scene:
    def __init__(self):
        self.all_sprites = pygame.sprite.Group()

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.QUIT:
                return False
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    return False
            
            self.other_events(e)

    def other_events(self, event):
        pass

    def update(self):
        pass

    def render(self, screen):
        pass

