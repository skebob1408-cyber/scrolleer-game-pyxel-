import pyxel


class Player:

    def __init__(self, img_page, u, v, w, h, health):
        self.health = 3
        self.speed = 4
        self.y = 180
        self.x = 95
        self.img_link = (img_page, u, v, w, h)

    def update(self):

        if pyxel.btn(pyxel.KEY_W):
            self.y -= self.speed
        if pyxel.btn(pyxel.KEY_S):
            self.y += self.speed
        if pyxel.btn(pyxel.KEY_A):
            self.x -= self.speed
        if pyxel.btn(pyxel.KEY_D):
            self.x += self.speed
