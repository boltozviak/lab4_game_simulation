import pygame
import sys
from src.settings import WINDOW_WIDTH, WINDOW_HEIGHT, FPS
from src.heroes import Gambler, Priest
from src.scenes.battle_scene import BattleScene
from src.entities.audio_player import AudioPlayer


def main():
    pygame.init()
    
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Гуси атакуют!")
    pygame.display.set_icon(pygame.image.load("data/images/other/game_icon_4.png"))
    
    clock = pygame.time.Clock()
    
    gambler = Gambler(
        "Игрок", 
        "data/images/heroes/gambler.png",
        "data/images/heroes/gambler_final_hoared.png",
        330, 493, 
        use_topleft=True
    )
    
    priest = Priest(
        "Священник",
        "data/images/heroes/priest.png",
        "data/images/heroes/priest_final1_hoared.png",
        800, 496,
        use_topleft=True
    )
    
    heroes = [gambler, priest]
    
    battle_scene = BattleScene(heroes)
    
    audio_player = AudioPlayer("data/audio/music")
    audio_player.set_volume(0.3)
    
    running = True
    while running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_d:
                    audio_player.next_track()
        
        battle_scene.handle_events(events)
        
        battle_scene.update()
        
        battle_scene.render(screen)
        
        pygame.display.flip()
        clock.tick(FPS)
    
    audio_player.stop()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
