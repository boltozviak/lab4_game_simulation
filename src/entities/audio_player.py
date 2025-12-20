import pygame
from os import walk
from os.path import join


class AudioPlayer:
    def __init__(self):
        pygame.mixer.init()

        self.ost = self.audio_importer("data/audio/music")
        self.effects = self.audio_importer("data/audio/effects")

        self.ost_names = list(self.ost.keys())
        self.curr_ost_index = 0

        self.curr_ost = self.ost[self.ost_names[self.curr_ost_index]]
        self.curr_ost.play(-1)


    def play_effect(self, name: str) -> None:
        self.sounds[name].play()

    def change_ost(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_d:
            self.curr_ost.stop()
            self.curr_ost_index = (self.curr_ost_index + 1) % len(self.ost_names)
            self.curr_ost = self.ost[self.ost_names[self.curr_ost_index]]
            self.curr_ost.play(-1)
            pygame.time.wait(200)

    @staticmethod
    def audio_importer(*path):
        audio_dict = {}
        for folder_path, _, file_names in walk(join(*path)):
            for file_name in file_names:
                audio_dict[file_name.split('.')[0]] = pygame.mixer.Sound(join(folder_path, file_name))
        return audio_dict
