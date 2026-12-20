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
from enemies import HOSTILE, ELITE, TYPE
from interface import GUI
from particules import BULLET, XP_GEM
from constant import *

class MAIN:
    def __init__(self):
        # Init Window
        self.pygame_launch()

        # Init enemies timer
        self.lastSpawn = 0
        self.spawnCooldown = SPAWN_COOLDOWN

        # Init shooting variables
        self.bullets = []
        self.last_shot = 0
        self.shoot_delay = 250   #(ms)

        # XP 
        self.gems = []

        # Init of GUIs
        self.gui = GUI()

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

    def shoot(self):
        now = pg.time.get_ticks()
        if now - self.last_shot < self.shoot_delay:
            return

        direction = pg.math.Vector2(pg.mouse.get_pos()) - pg.math.Vector2(self.player.sprite.center)
        if direction.length_squared() == 0:
            return  # on évite normalize() sur un vecteur nul

        self.last_shot = now
        self.bullets.append(BULLET(*self.player.sprite.center, direction))

    def draw_xp_bar(self):
        width = self.window.get_width()
        height = 16
        ratio = self.player.xp / self.player.xp_needed

        pg.draw.rect(self.window, (20, 20, 60), (0, 0, width, height))                  # background
        pg.draw.rect(self.window, (60, 120, 255), (0, 0, int(width * ratio), height))   # filling
        pg.draw.rect(self.window, (255, 255, 255), (0, 0, width, height), 2)            # border

        level_text = self.gui.font.render(f"LV {self.player.level}", True, (255, 255, 255))
        self.window.blit(level_text, level_text.get_rect(topright=(width - 10, height + 4)))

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

            # Player shooting
            if pg.mouse.get_pressed()[0]:
                self.shoot()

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
            healthDisplay = self.gui.font.render(f"Player Health: {self.player.health}", True, (255, 220, 90))

            # Bullet management
            screen_rect = self.window.get_rect()
            for bullet in self.bullets[:]:
                bullet.move()

                # Hors de l'écran : on supprime
                if not screen_rect.colliderect(bullet.sprite):
                    self.bullets.remove(bullet)
                    continue

                # Touche un ennemi : on supprime les deux
                for enemy in self.enemies[:]:
                    if bullet.sprite.colliderect(enemy.sprite):
                        enemy.health -= 10
                        if enemy.health <= 0:
                            self.enemies.remove(enemy)
                            if enemy.type == TYPE.Elite:
                                self.gems.append(XP_GEM(*enemy.sprite.center, 5))
                            else:
                                self.gems.append(XP_GEM(*enemy.sprite.center))
                        self.bullets.remove(bullet)
                        break

            # Pick up XP
            player_center = pg.math.Vector2(self.player.sprite.center)
            for gem in self.gems[:]:
                distance = player_center.distance_to((gem.x, gem.y))

                # When attracted the gem follow the player
                if distance < self.player.magnet_range:
                    gem.attracted = True
                if gem.attracted:
                    gem.move_towards(player_center)

                if self.player.sprite.colliderect(gem.sprite):
                    self.player.gain_xp(gem.value)
                    self.gems.remove(gem)

            # Clear Window
            self.clear_screen()

            # Drawing everything
            pg.draw.rect(self.window, PLAYER_RGB, self.player.sprite)
            for gem in self.gems:
                gem.draw(self.window)
            for enemy in self.enemies:
                pg.draw.rect(self.window, ENEMY_RGB, enemy.sprite)
            for bullet in self.bullets:
                pg.draw.rect(self.window, (255, 255, 0), bullet.sprite)
            
            self.draw_xp_bar()
            
            # Display health
            self.window.blit(healthDisplay, healthDisplay.get_rect(center=(200, 50)))

            # Display updates
            pg.display.flip() 

            # Cap FPS to 60
            self.clock.tick(FPS)





# ==== Code ====
if __name__ == '__main__':
    main = MAIN()