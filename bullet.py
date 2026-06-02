class Bullet:

    def __init__(self, x, y, img_page, u, v, w, h):
        self.damage = 2
        self.speed = 10
        self.x = x
        self.y = y
        self.img_link = (img_page, u, v, w, h)

    def update(self):
        self.y -= self.speed
