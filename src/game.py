import pygame
from src.settings import FPS, WINDOW_WIDTH, WINDOW_HEIGHT
from os.path import join
from src.base_classes.characters import Character
from src.base_classes.goose import Goose
from src.entities.audio_player import AudioPlayer
from src.scenes.battle_scene import BattleScene


# class Game:
#     def __init__(self):
#         pygame.init()
#         pygame.display.set_caption("Националь")
#         pygame.display.set_icon(pygame.image.load(join("src", "images", "other", "game_icon_4.png")))
#         self.scenes = {}
#         # self.current_scene = BattleScene()
#         self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
#         self.clock = pygame.time.Clock()
#         self.audio_player = AudioPlayer()

#         self.menu_buttons = ["Attack", "Fients", "Inventory", "Pay of debt"]

#         #groups
#         self.all_sprites = pygame.sprite.Group()

#         #data


#         self.book = Goose("green_book", self.icons_surfs["green_book"], 720, 600)
#         self.porridge = Goose("green_porridge-1", self.icons_surfs["green_porridge-1"], 720, 700)
#         self.slots = Goose("green_slots-1", self.icons_surfs["green_slots-1"], 620, 600)
#         self.vert = Goose("green_vert-1", self.icons_surfs["green_vert-1"], 620, 700)
#         self.wine = Goose("green_wine-1", self.icons_surfs["green_wine-1"], 520, 700)
#         self.energetic = Goose("green_energ-1", self.icons_surfs["green_energ-1"],520, 600)
#         self.all_sprites.add(self.energetic, self.book, self.porridge, self.wine, self.slots, self.vert)

#         #####
#         self.goose_classic = Goose("classic", self.geese_surfs["classic"], 100, 350)
#         self.goose_big = Goose("big", self.geese_surfs["big"], 300, 450)
#         self.goose_heal = Goose("healer", self.geese_surfs["healer"], 500, 350)
#         self.goose_nazi = Goose("nazi", self.geese_surfs["nazi"], 700, 450)
#         self.goose_london = Goose("london", self.geese_surfs["london"], 900, 350)
#         self.all_sprites.add(self.goose_classic, self.goose_big, self.goose_heal, self.goose_london, self.goose_nazi)
        
#         self.player_characters = ["gambler", "priest"]
#         self.player_gambler = Character("gambler", self.back_surfs["gambler"], 330, WINDOW_HEIGHT + 2)
#         self.player_priest = Character("priest", self.back_surfs["priest"], 800, WINDOW_HEIGHT)
#         self.all_sprites.add(self.player_gambler, self.player_priest)

#         #ui
#         self.ui = UI(self.menu_buttons, self.player_characters)


#     def import_assets(self):
#         self.back_surfs = folder_importer("src", "images", "heroes")
#         self.geese_surfs = folder_importer("src", "images", "geese")
#         self.bg_surfs = folder_importer("src", "images", "other")
#         self.icons_surfs = folder_importer("src", "images", "items")

#     def run(self):
#         running = True

#         while running:
#             dt = self.clock.tick() / 1000
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     running = False
                
#                 self.audio_player.change_ost(event)
            
#             #update
#             self.all_sprites.update(dt)
#             self.ui.update()

#             #draw
#             self.screen.blit(self.bg_surfs["bg"], (0, 0))
#             self.all_sprites.draw(self.screen) 
#             self.ui.draw()
#             pygame.display.update()
        
#         pygame.quit()




class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Националь")
        pygame.display.set_icon(pygame.image.load(join("data", "images", "other", "game_icon_4.png")))
        self.scenes = {}
        self.current_scene = BattleScene()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.audio_player = AudioPlayer()

    def run(self):
        running = True

        while running:
            running = self.current_scene.handle_events(pygame.event.get())
            self.current_scene.update()
            self.current_scene.render(self.screen)
            self.clock.tick(FPS)
        
        pygame.quit()
