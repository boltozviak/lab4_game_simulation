import pygame
from src.base_classes.stage import Stage


class TargetSelectStage(Stage):
    def __init__(self, battle_scene, action_type):
        super().__init__()
        self.battle_scene = battle_scene
        self.action_type = action_type
        self.selected_index = 0
        self.targets = []
        self.setup_ui()

    def setup_ui(self):
        self.all_sprites.empty()
        self.targets.clear()
        
        self.targets = [g for g in self.battle_scene.geese if g.is_alive]
        
        if self.targets:
            self.selected_index = min(self.selected_index, len(self.targets) - 1)
            self.update_selection()

    def update_selection(self):
        for i, goose in enumerate(self.targets):
            if i == self.selected_index:
                goose.set_selected(True)
            else:
                goose.set_selected(False)

    def other_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                if self.targets:
                    self.selected_index = (self.selected_index - 1) % len(self.targets)
                    self.update_selection()
            elif event.key == pygame.K_RIGHT:
                if self.targets:
                    self.selected_index = (self.selected_index + 1) % len(self.targets)
                    self.update_selection()
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                self.select_target()
            elif event.key == pygame.K_ESCAPE:
                for goose in self.targets:
                    goose.set_selected(False)
                self.battle_scene.switch_to_action_select()

    def select_target(self):
        if not self.targets or self.selected_index >= len(self.targets):
            return
        
        target = self.targets[self.selected_index]
        
        for goose in self.targets:
            goose.set_selected(False)
        
        if self.action_type == "attack":
            self.battle_scene.execute_attack(target)
        elif self.action_type == "ability":
            self.battle_scene.execute_ability(target)

    def restart(self):
        self.selected_index = 0
        self.setup_ui()
