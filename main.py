import pyxel
from player import Player
from bullet import Bullet
from enemy import Enemy
from my_function import collision  # импорты + переменные и 1 масив
bullets = []
HEIGHT = 180
WIDTH = 240
enemy = Enemy(0, 0, 0, 32, 32)

pyxel.init(HEIGHT, WIDTH)  # инициация высоты и ширины
pyxel.load("my_resource.pyxres")  # загружаем картинку
player = Player(1, 0, 0, 32, 32)  # приравниваем для удобства и ещё для чегото

def update():  # движение + обновление + ии
    enemy.update()

    player.update()  # стрельба
    if pyxel.btn(pyxel.KEY_SPACE):
        bullets.append(Bullet(player.x, player.y, 2, 0, 0, 10, 10))

    bulldel = -1
    for i in range(len(bullets)):  # запись пуль в масив и проход по каждой из них
        bullets[i].update()
        collision(bullets[i], enemy)
        if bullets[i].y < 0:  # тут проверяем на уход за экран
            bulldel = i

    if bulldel != -1:  # здесь удаление пуль из масива
        bullets.pop(bulldel)



def draw():  # отрисовка всего
    pyxel.cls(0)
#    pyxel.circ(enemy.x, enemy.y, 4,  pyxel.COLOR_ORANGE)
    pyxel.blt(player.x, player.y, *player.img_link, 0)
    for bullet in bullets:
        pyxel.blt(bullet.x, bullet.y - 18, *bullet.img_link, 0)
    pyxel.blt(enemy.x, enemy.y, *enemy.img_link, 0)


pyxel.run(update, draw)
