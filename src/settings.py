import pygame
from os import walk
from os.path import join


WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
FPS = 60

GOOSE_POSITIONS = [
    (100, 350),
    (300, 450),
    (500, 350),
    (700, 450),
    (900, 350),
]

HERO_POSITIONS = {
    'gambler': (330, 493),
    'priest': (800, 496)
}

IMAGES_PATH = "data/images"

COLORS = {
    'black': '#000000',
    'purple': '#B67CF4',
    'dark_purple': '#9247e2',
    'white': '#ffffff',
    'red': '#FF0000',
    'green': '#00FF00',
    'blue': '#0000FF',
    'gray': '#808080',
    'light_gray': '#C0C0C0',
}

SLOT_PRIZES = ["Энергетик", "Каша", "Кагор", "Сметана"]

ITEM_EFFECTS = {
    "Энергетик": {"type": "energy", "amount": 30},
    "Каша": {"type": "heal", "amount": 40},
    "Кагор": {"type": "heal", "amount": 20, "energy": 15},
    "Сметана": {"type": "heal", "amount": 60},
}


def folder_importer(*path):
    surfs = {}
    for folder_path, _, file_names in walk(join(*path)):
        for file_name in file_names:
            if file_name.startswith('.') or not file_name.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                continue
            full_path = join(folder_path, file_name)
            surfs[file_name.split('.')[0]] = pygame.image.load(full_path).convert_alpha()
    return surfs
