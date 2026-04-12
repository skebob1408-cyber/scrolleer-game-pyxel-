import pyxel


class Enemy:

    def __init__(self, img_page, u, v, w, h):
        self.speed = 3.5
        self.health = 1
        self.y = pyxel.rndi(0, 80)
        self.x = pyxel.rndi(0, 160)
        self.img_link = (img_page, u, v, w, h)
        self.w = 240
        self.h = 180

    def update(self):
        self.x -= self.speed
        if self.x < 10:
            self.speed = -self.speed
        if self.x > 160:
            self.speed = -self.speed
