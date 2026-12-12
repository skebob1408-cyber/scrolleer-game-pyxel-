import random


class Stars:

    starTypes = ((0, 0, 56, 8, 10), (0, 9, 56, 5, 5), (0, 11, 64, 5, 5), (0, 6, 67, 5, 5), (0, 13, 61, 3, 3), (0, 2, 68, 3, 3))

    def __init__(self):
        self.x = random.randint(0, 180)
        self.y = random.randint(0, 240)
        i = random.randint(0, 100)
        c = random.randint(1, 3)
        e = random.randint(4, 5)
        if i <= 5:
            self.img_link = self.starTypes[0]
            self.speed = 0.3
        elif 5 < i <= 35:
            self.img_link = self.starTypes[c]
            self.speed = 0.2
        else:
            self.img_link = self.starTypes[e]
            self.speed = 0.1

    def update(self):
        self.y += self.speed
        if self.y > 240:
            self.y = -10
            self.x = random.randint(0, 180)