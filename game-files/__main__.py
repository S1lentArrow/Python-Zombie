""" 
    Fichier main du projet "Zombie survivor multijoueur"
    But : créer un jeux type survivor avec vagues, stats, boutiques, upgrade, ...
    Essayer d'implémenter du multijoueur en ligne, sur un même réseau
    Partir de zéro sans IA, uniquement pour expliquer Pygame
"""

import pygame as pg
import random as rnd

# Other files
from player import PLAYER
from enemies import HOSTILE
from enemies import ELITE
from constant import *

class MAIN:
    def __init__(self):
        # Init Window
        self.pygame_launch()

        # Init enemies timer
        self.lastSpawn = 0
        self.spawnCooldown = SPAWN_COOLDOWN

        # Init the font
        self.font = pg.font.Font("game-files/assets/fonts/SUPERSTAR.ttf", 64)

        # Init main loop
        self.running = True
        self.player = PLAYER()
        self.enemies = []
        self.main_loop()

        # Close pygame
        pg.quit()

    def pygame_launch(self):
        # Init
        pg.init()

        # Window settings
        self.window = pg.display.set_mode((WIDTH, HEIGHT))
        pg.display.set_caption("Zombie Survivor")

        # Init clock
        self.clock = pg.time.Clock()

    def spawn_enemies(self, number):
        now = pg.time.get_ticks()
        if now - self.lastSpawn >= self.spawnCooldown:
            self.lastSpawn = now
            for i in range(0, number):
                x = rnd.randint(0, 1920)
                y = rnd.randint(0, 1080)
                if rnd.randint(1, 100) <= self.player.elitChance:
                    enemy = ELITE(30, x, y)
                else:
                    enemy = HOSTILE(20, x, y)
                self.enemies.append(enemy)

    def separate_enemies(self):
        for i, a in enumerate(self.enemies):
            for b in self.enemies[i + 1:]:
                if a.sprite.colliderect(b.sprite):
                    push = pg.math.Vector2(a.x - b.x, a.y - b.y)
                    if push.length() == 0:
                        # SAme place : random direction
                        push = pg.math.Vector2(rnd.uniform(-1, 1), rnd.uniform(-1, 1))
                        if push.length() == 0:
                            continue
                    push.scale_to_length(1.5)
                    a.x += push.x
                    a.y += push.y
                    b.x -= push.x
                    b.y -= push.y
                    a.update_rect()
                    b.update_rect()


    def clear_screen(self):
        self.window.fill(BACKGROUND_RGB) 

    def main_loop(self):
        # main loop
        while self.running:
            # Events
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    self.running = False

            # Player movements
            keyPressed = pg.key.get_pressed()
            direction = pg.math.Vector2(
                keyPressed[pg.K_d] - keyPressed[pg.K_q],
                keyPressed[pg.K_s] - keyPressed[pg.K_z],
            )

            # Check is vector is 0 and than normilize it
            if direction.length_squared() > 0:
                direction = direction.normalize()

            # Move player
            self.player.move(direction.x, direction.y)

            # Spawn enemies
            self.spawn_enemies(rnd.randint(2, 4))

            # Move enemies + colision
            for enemy in self.enemies:
                enemy.move(self.player.x, self.player.y)
                # Check colision
                if self.player.sprite.colliderect(enemy.sprite):
                    self.player.take_damage(enemy.dmg)
            self.separate_enemies()

            # Check player health
            if self.player.health <= 0:
                print("Game Over")
                self.running = False
            
            # Display health
            healthDisplay = self.font.render(f"Player Health: {self.player.health}", True, (255, 220, 90))

            # Update Window
            self.clear_screen()
            pg.draw.rect(self.window, PLAYER_RGB, self.player.sprite)
            for enemy in self.enemies:
                pg.draw.rect(self.window, ENEMY_RGB, enemy.sprite)
            
            # Display health
            self.window.blit(healthDisplay, healthDisplay.get_rect(center=(240, 50)))

            # Display updates
            pg.display.flip() 

            # Cap FPS to 60
            self.clock.tick(FPS)





# ==== Code ====
if __name__ == '__main__':
    main = MAIN()