from src.settings import *


class UI:
    def __init__(self, buttons, characters):
        self.display_surface = pygame.display.get_surface()
        self.font = pygame.font.Font("src/fonts/BLAGOVEST.ttf", 30)
        self.left = 0
        self.top = 420
        # self.buttons_for_choose = [] # add x, y for options for choose
        self.buttons = buttons
        self.characters = characters
    
        self.items_sprites = pygame.sprite.Group()

        #control
        self.general_options = ["Атаковать", "Приёмы", "Инвентарь", "Отдать долг"]
        self.row_index = {"row": 0}
        self.state = "general"

    def input(self):
        keys = pygame.key.get_just_pressed()
        if self.state == "general":
            self.row_index["row"] = (self.row_index["row"] + int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])) % 4
            if keys[pygame.K_SPACE]:
                self.state = self.general_options[self.row_index['row']]

        # elif self.state == "attack":


    def quad_select(self):
        #rows
        rows = 4
        for row in range(rows):
            x = 0 + 310 / 2
            y = 410 + 220 / 2 + (220 / 4) * row
            i = row
            colour = COLORS["dark_purple"] if row == self.row_index["row"] else COLORS["black"]

            text_surf = self.font.render(self.general_options[i],  True, colour)
            text_rect = text_surf.get_frect(center = (x, y))
            self.display_surface.blit(text_surf, text_rect)
    
    def inventory_select(self):
        # rect = pygame.FRect(320, 500, 400, 200)
        # pygame.draw.rect(self.display_surface, COLORS['black'], rect, 0, 4)
        ...


    def update(self):
        self.input()

    def draw(self):
        match self.state:
            case "general":
                self.quad_select()
            # case "attack":
                # self.attack_select()
            # case "feints"
                # self.feints_select()
            case "Инвентарь":
                self.inventory_select()
            # case "pay_debt"
                # self.debt_payment()
