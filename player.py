"""
    Tout ce qui concerne le joueur, son apparence, son inventaire, ses PV, ...
"""

import pygame as pg
from constant import *

class PLAYER:
    def __init__(self, x=WIDTH/2, y=HEIGHT/2):
        self.x = x
        self.y = y
        self.speed = SPEED
        self.health = 100
        self.lastHit = 0
        self.invisible_ms = INVISIBLE_MS

        self.elitChance = 10

        # Player Img
        self.update_rect(20)

    def move(self, x, y):
        # Move player
        self.x += x * self.speed
        self.y += y * self.speed

        # Update rect
        self.update_rect(20)

    def update_rect(self, size):
        self.sprite = pg.Rect(self.x, self.y, size, size)

    def take_damage(self, amount):
        now = pg.time.get_ticks()
        if now - self.lastHit >= self.invisible_ms:
            self.health -= amount
            self.lastHit = now
            if self.health < 0:
                self.health = 0