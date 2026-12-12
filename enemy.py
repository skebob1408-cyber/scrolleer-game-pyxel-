import pyxel
import random


class Enemy:

    def __init__(self, img_page, u, v, w, h, speed, health,):
        self.speed = 4
        self.health = 4
        self.y = pyxel.rndi(10, 80)
        self.x = pyxel.rndi(10, 160)
        self.img_link = (img_page, u, v, w, h)
        self.w = 16
        self.h = 16
        self.death_frame = 0
        self.debris_duration = 60
        self.live_cycle = 0
        self.is_dead = False


    def update(self):
        if self.is_dead:
            elapsed = pyxel.frame_count - self.death_frame
            if elapsed > 40:
                self.img_link = (0, 48, 0, 16, 16)
            elif elapsed > 20:
                self.img_link = (0, 32, 0, 16, 16)
            return

        self.x -= self.speed
        if self.x < 10:
            self.speed = -self.speed
        if self.x > 160:
            self.speed = -self.speed

    def death(self, img_page, u, v, w, h):
        self.img_link = (img_page, u, v, w, h)
        self.w = w
        self.h = h
        self.speed = 0
        self.is_dead = True
        self.death_frame = pyxel.frame_count
