import pygame
import os
import random


class AudioPlayer:
    def __init__(self, music_folder="data/audio/music"):
        pygame.mixer.init()
        self.music_folder = music_folder
        self.music_files = []
        self.current_track_index = 0
        
        self.load_music_list()
        
        if self.music_files:
            self.play_current_track()
    
    def load_music_list(self):
        if os.path.exists(self.music_folder):
            for file in os.listdir(self.music_folder):
                if file.endswith(('.mp3', '.wav', '.ogg')):
                    full_path = os.path.join(self.music_folder, file)
                    self.music_files.append(full_path)
            
            if self.music_files:
                random.shuffle(self.music_files)
    
    def play_current_track(self):
        if self.music_files and self.current_track_index < len(self.music_files):
            try:
                pygame.mixer.music.load(self.music_files[self.current_track_index])
                pygame.mixer.music.play()
                print(f"Играет: {os.path.basename(self.music_files[self.current_track_index])}")
            except Exception as e:
                print(f"Ошибка воспроизведения музыки: {e}")
    
    def next_track(self):
        if not self.music_files:
            return
        
        self.current_track_index = (self.current_track_index + 1) % len(self.music_files)
        pygame.mixer.music.stop()
        self.play_current_track()
    
    def previous_track(self):
        if not self.music_files:
            return
        
        self.current_track_index = (self.current_track_index - 1) % len(self.music_files)
        pygame.mixer.music.stop()
        self.play_current_track()
    
    def stop(self):
        pygame.mixer.music.stop()
    
    def set_volume(self, volume):
        pygame.mixer.music.set_volume(volume)
    
    def toggle_pause(self):
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()
