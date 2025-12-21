from randint import randint
import pygame

from src.base_classes.stage import Stage
from src.entities.window import Window
from src.entities.picture import Picture
from src.enemies.geese import ClassicGoose
from src.base_classes.characters import Character

from src.settings import COLORS


class AttackStage(Stage):
    ...