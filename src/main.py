import pygame
import os
from pygamevideo import Video

 
    
pygame.init()
screen = pygame.display.set_mode((1600, 1400))
done = False
clock = pygame.time.Clock()

video = Video("goose_dance.mp4")
video.play()

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    
    video.draw_to(screen, (0, 0))
    screen.fill((0, 0, 0))
    # screen.blit(get_image("images/гусь1.jpeg"), (20, 20))
    # screen.blit(get_image("images/begin.png"), (100, 100))
    # screen.blit(get_image("images/settings.png"), (300, 300))
    # screen.blit(get_image("images/left.png"), (500, 500))

    pygame.display.flip()
    clock.tick(60)

# class SceneBase:
#     def __init__(self):
#         self.next = self

#     def process_input(self, events):
#         print("input")

#     def update(self):
#         print("update")

#     def render(self, screen):
#         print("render")

#     def switch_to_scene(self, next_scene):
#         self.next = next_scene

# main()