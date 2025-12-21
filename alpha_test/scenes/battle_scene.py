import pygame

from src.scenes.prepare_scene import PrepareStage
from src.scenes.attack_stage import AttackStage
from src.scenes.debt_stage import DebtStage
from src.scenes.inventory_stage import InventoryStage
from src.scenes.fients_stage import FientsStage
from src.base_classes.scene import Scene
from src.base_classes.stage import Stage

from src.entities.audio_player import AudioPlayer
from src.entities.picture import Picture
from src.entities.button import Button
from src.entities.text import Text
from src.base_classes.goose import Goose
from src.base_classes.character import Character

from src.settings import COLORS


class BattleScene(Scene):
    def __init__(self,):
        self.audio_player = AudioPlayer()
        self.all_sprites = pygame.sprite.Group()
        self.stages = [PrepareStage(), AttackStage(), DebtStage(), InventoryStage(), FientsStage()]
        self.init_buttons()
        self.curr_stage = 0
        self.curr_button = 0
        self.menu = True

    def init_buttons(self):
        messages = ["Атаковать", "Приёмы", "Инвентарь", "Отдать долг"]
        self.buttons = []
        for i, message in enumerate(messages):
            but = Button(message, COLORS["purple"], COLORS["dark_purple"], (155, 520 + 55 * i))
            self.buttons.append(but)
            self.all_sprites.add(but)
        self.curr_button = 0

    def other_events(self, event):
        if self.menu:
            next_but = self.curr_button
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    next_but -= 1
                    if next_but < 0:
                        next_but = 0
                    self.audio_player.play_sound("button_change")
                    self.change_button(next_but)
                elif event.key == pygame.K_DOWN:
                    next_but += 1
                    if next_but > 3:
                        next_but = 3
                    self.audio_player.play_sound("button_change")
                    self.change_button(next_but)
                elif event.key == pygame.K_RETURN:
                    self.menu = False
                    self.curr_stage = self.curr_button
                    self.stages[self.curr_stage].restart()
                    self.buttons[self.curr_button].deactivate()
                    self.audio_player.play_sound("button_change")
        else:
            self.menu = self.stages[self.curr_stage].other_events(event)
            if self.menu:
                self.buttons[self.curr_button].activate()
                self.curr_stage = 4

    def change_button(self, next_but: int):
        if self.curr_button != next_but:
            self.buttons[self.curr_button].deactivate()
            self.buttons[next_but].activate()
            self.curr_button = next_but

    def update(self):
        self.stages[self.curr_stage].update()
        return super().update()
    
    def render(self, screen):
        screen.fill(COLORS["black"])
        self.all_sprites.update()
        self.all_sprites.draw(screen)
        self.stages[self.curr_stage].render(screen)
        pygame.display.flip()