"""
    FIchier qui gère tout l'affichage du text et de l'interface du jeu.
"""

import pygame as pg
from constant import *

class GUI:
    def __init__(self):
        # init fonts
        self.font = pg.font.Font("game-files/assets/fonts/SUPERSTAR.ttf", 55)

        # health bar

        # XP bar