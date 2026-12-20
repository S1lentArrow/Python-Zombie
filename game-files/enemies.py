"""
    Toute la partie qui gère les énemies
"""

import pygame as pg
from constant import *
from enum import Enum

class TYPE(Enum):
    Classic = 1
    Elite = 2

class HOSTILE:
    def __init__(self, size=20, x=0, y=0):
        self.x = x
        self.y = y
        self.size = size
        self.speed = SPEED * 0.6
        self.health = 20
        self.lastHit = 0
        self.dmg = 10
        self.invisible_ms = INVISIBLE_MS
        self.type = TYPE.Classic

        # Mob Img
        self.update_rect()

    def move(self, playerX, playerY):
        # Vector between player and enemi
        direction = pg.math.Vector2(playerX - self.x, playerY - self.y)
        distance = direction.length()

        if distance > self.speed:
            # Far : run with at speed limit
            direction.scale_to_length(self.speed)
            self.x += direction.x
            self.y += direction.y

        # Update rect
        self.update_rect()
    
    def update_rect(self):
        self.sprite = pg.Rect(self.x, self.y, self.size, self.size)

    def take_damage(self, amount):
        now = pg.time.get_ticks()
        if now - self.lastHit >= self.invisible_ms:
            self.health -= amount
            self.lastHit = now

class ELITE(HOSTILE):
    def __init__(self, size=20, x=0, y=0):
        super().__init__(size, x, y)
        self.health = 50
        self.dmg = 16
        self.type = TYPE.Elite