import pyxel


class Enemy:

    def __init__(self, img_page, u, v, w, h, health):
        self.speed = 4
        self.health = 4
        self.y = pyxel.rndi(0, 80)
        self.x = pyxel.rndi(0, 160)
        self.img_link = (img_page, u, v, w, h, health)
        self.w = 16
        self.h = 16

    def update(self):
        self.x -= self.speed
        if self.x < 10:
            self.speed = -self.speed
        if self.x > 160:
            self.speed = -self.speed
