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

class XP_GEM(PARTICULES):
    def __init__(self, x, y, value=1):
        super().__init__(x, y, 8)
        self.value = value
        self.speed = 7
        self.attracted = False
        self.color =  (0, 255, 200) if self.value < 5 else (255, 200, 0)

    def move_towards(self, target):
        direction = pg.math.Vector2(target) - pg.math.Vector2(self.x, self.y)
        dist = direction.length()
        if dist > 0:
            direction.scale_to_length(min(self.speed, dist))
            self.x += direction.x
            self.y += direction.y
            self.update_rect(4)

    def draw(self, surface):
        cx, cy = self.sprite.center
        r = 7
        points = [
            (cx, cy - r),
            (cx + r * 0.7, cy),
            (cx, cy + r),
            (cx - r * 0.7, cy), 
        ]
        pg.draw.polygon(surface, self.color, points)



