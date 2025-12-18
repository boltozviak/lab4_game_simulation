import pygame
from src.settings import WINDOW_WIDTH, WINDOW_HEIGHT
from os.path import join
from src.supports import folder_importer, audio_importer
from src.characters import Character

class Game:
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Purple Haze")
        # pygame.display.set_icon(pygame.image.load(join("data", "images", "icon_for_app.jpg"))) - заменить иконку
        self.clock = pygame.time.Clock()
        self.running = True
        self.import_assets()

        #groups
        self.all_sprites = pygame.sprite.Group()

        #data
        self.player_gambler = Character("gambler", self.back_surfs["gambler"], 330, WINDOW_HEIGHT + 2)
        self.player_priest = Character("priest", self.back_surfs["priest"], 800, WINDOW_HEIGHT)
        self.all_sprites.add(self.player_gambler, self.player_priest)

    def import_assets(self):
        self.back_surfs = folder_importer("src", "images", "heroes")
        self.bg_surfs = folder_importer("src", "images", "other")

    def run(self):
        while self.running:
            dt = self.clock.tick() / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            self.all_sprites.update(dt)

            self.display_surface.blit(self.bg_surfs["bg"], (0, 0))
            self.all_sprites.draw(self.display_surface)
            pygame.display.update()
        
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
