import pygame
from os import walk
from os.path import join


WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
FPS = 60

GOOSE_POS = {
    "left-left": (),
    "left": (),
    "middle": (),
    "right": (),
    "right-right": ()
}

COLORS = {
    'black': '#000000',
    'purple': '#B67CF4',
    'dark_purple': '#9247e2',
    'white': '#ffffff',
}

SLOT_PRIZES = ["Энергетик", "Каша", "Кагор", "Сметана"]

def folder_importer(*path):
    surfs = {}
    for folder_path, _, file_names in walk(join(*path)):
        for file_name in file_names:
            if file_name.startswith('.') or not file_name.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                continue
            full_path = join(folder_path, file_name)
            surfs[file_name.split('.')[0]] = pygame.image.load(full_path).convert_alpha()
    return surfs

