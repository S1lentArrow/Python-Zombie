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

        self.xp = 0
        self.level = 1
        self.xp_needed = 5
        self.magnet_range = 100  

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

    def gain_xp(self, amount):
        self.xp += amount
        # while : gain multiple levels in one time
        while self.xp >= self.xp_needed:
            self.xp -= self.xp_needed
            self.level += 1
            self.xp_needed = int(self.xp_needed * 1.4) + 2  # la courbe se durcit
            self.on_level_up()
    
    def on_level_up(self):
        # PLaceholder function to put upgrades after
        print(f"Niveau {self.level} !")

    def take_damage(self, amount):
        now = pg.time.get_ticks()
        if now - self.lastHit >= self.invisible_ms:
            self.health -= amount
            self.lastHit = now
            if self.health < 0:
                self.health = 0