import pyxel
from player import Player
from bullet import Bullet
from enemy import Enemy
from my_function import collision  # импорты + переменные и 1 масив

bullets = []
HEIGHT = 180
WIDTH = 240
app = []
pyxel.init(HEIGHT, WIDTH)  # инициация высоты и ширины
pyxel.load("my_resource.pyxres")  # загружаем картинку
player = Player(1, 0, 0, 20, 20)  # приравниваем для удобства и ещё для чегото
delete = []
cargo200 = []
enemies = []
for w in range(3):
    enemies.append(Enemy(0, 0, 0, 20, 20, 4))


def update():  # движение + обновление + ии

    player.update()  # обновление объекта игрока

    if pyxel.btn(pyxel.KEY_SPACE):  # если жмали пробел -> создаем и добавляем в список объект пульки
        bullets.append(Bullet(player.x, player.y, 2, 0, 0, 10, 10))

    enemdel = -1  # кого удалить из врагов (индекс)
    bulldel = -1  # какую пульку удалить




    for i in range(len(bullets)):  # проход по массиву пулек
        bullets[i].update()
        if bullets[i].y < 0:  # тут проверяем на уход за экран
                bulldel = i

        for q in range(len(enemies)):  # проход по массиву врагов
            if collision(bullets[i], enemies[q]):  # узнаем, что в кого то попало
                print("попадание", bullets[i].x, bullets[i].y, enemies[q].y, enemies[q].x, enemies[q].h, enemies[q].w)
                enemies[q].health -= 1
                print(q, "q")
                print(enemies[q].health)
                if enemies[q].health <= 0:
                    enemdel = q


    if enemdel != -1:
        enemies.pop(enemdel)

    if bulldel != -1:  # здесь удаление пуль из масив
        bullets.pop(bulldel)

    for e in enemies:
        e.update()


def draw(): #отрисовка всего

    pyxel.cls(0)
    pyxel.blt(player.x, player.y, *player.img_link, 0)
    for bullet in bullets:
        pyxel.blt(bullet.x, bullet.y - 18, *bullet.img_link, 0)
    for o in range(len(enemies)):
        if len(enemies) != 0:
            pyxel.blt(enemies[o].x, enemies[o].y, *enemies[o].img_link, 0)


pyxel.run(update, draw)