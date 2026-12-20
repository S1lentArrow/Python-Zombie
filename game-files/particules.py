"""
    Toute les particules de style mais aussi celle qui font des dégats. 
"""

import pygame as pg
from constant import *

class PARTICULES:
    def __init__(self, x, y, size):
        self.x = x
        self.y = y
        self.update_rect(5)

    def update_rect(self, size):
        self.sprite = pg.Rect(self.x, self.y, size*2, size)

class BULLET(PARTICULES):
    def __init__(self, x, y, direction, size="2"):
        super().__init__(x, y, size)
        self.speed = 2*SPEED

        self.direction = pg.math.Vector2(direction).normalize()
        self.update_rect(4)

    def move(self):
        self.x += self.direction.x * self.speed
        self.y += self.direction.y * self.speed
        self.update_rect(4)




