import pygame
from src.settings import WINDOW_WIDTH, WINDOW_HEIGHT
from os.path import join
from src.supports import folder_importer, audio_importer
from src.characters import Character
from src.ui import UI
from src.goose import Goose


class Game:
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Националь")
        pygame.display.set_icon(pygame.image.load(join("src", "images", "other", "game_icon_4.png")))
        self.clock = pygame.time.Clock()
        self.running = True
        self.import_assets()

        self.menu_buttons = ["Attack", "Fients", "Inventory", "Pay of debt"]
        pygame.mixer.music.load("src/audio/eclipse.mp3")
        pygame.mixer.music.play()

        #groups
        self.all_sprites = pygame.sprite.Group()

        #data

        # self.goose_big = Goose("holy_book", self.icons_surfs["holy_book"], 700, 500)
        # self.goose_heal = Goose("porridge", self.icons_surfs["porridge"], 700, 600)
        # self.goose_nazi = Goose("slotmachine", self.icons_surfs["slotmachine"], 800, 400)
        # self.goose_london = Goose("vertushka", self.icons_surfs["vertushka"], 800, 500)
        # self.goose_london = Goose("wine", self.icons_surfs["wine"], 800, 600)
        self.goose_classic = Goose("new_wine_icon", self.icons_surfs["new_wine_icon"],520, 600)
        self.all_sprites.add(self.goose_classic)

        #####
        self.goose_classic = Goose("classic", self.geese_surfs["classic"], 100, 350)
        self.goose_big = Goose("big", self.geese_surfs["big"], 300, 450)
        self.goose_heal = Goose("healer", self.geese_surfs["healer"], 500, 350)
        self.goose_nazi = Goose("nazi", self.geese_surfs["nazi"], 700, 450)
        self.goose_london = Goose("london", self.geese_surfs["london"], 900, 350)
        self.all_sprites.add(self.goose_classic, self.goose_big, self.goose_heal, self.goose_london, self.goose_nazi)
        
        self.player_characters = ["gambler", "priest"]
        self.player_gambler = Character("gambler", self.back_surfs["gambler"], 330, WINDOW_HEIGHT + 2)
        self.player_priest = Character("priest", self.back_surfs["priest"], 800, WINDOW_HEIGHT)
        self.all_sprites.add(self.player_gambler, self.player_priest)

        #ui
        self.ui = UI(self.menu_buttons, self.player_characters)


    def import_assets(self):
        self.back_surfs = folder_importer("src", "images", "heroes")
        self.geese_surfs = folder_importer("src", "images", "geese")
        self.bg_surfs = folder_importer("src", "images", "other")
        self.icons_surfs = folder_importer("src", "images", "items")

    def run(self):
        while self.running:
            dt = self.clock.tick() / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            #update
            self.all_sprites.update(dt)
            self.ui.update()

            #draw
            self.display_surface.blit(self.bg_surfs["bg"], (0, 0))
            self.all_sprites.draw(self.display_surface) 
            self.ui.draw()
            pygame.display.update()
        
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
