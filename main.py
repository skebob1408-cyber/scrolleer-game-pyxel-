import pyxel
from player import Player
from bullet import Bullet
from enemy import Enemy
from my_function import collision  #импорты + переменные и 1 масив
bullets = []
HEIGHT = 180
WIDTH = 240

pyxel.init(HEIGHT, WIDTH)  #инициация высоты и ширины
pyxel.load("my_resource.pyxres")  #загружаем картинку
player = Player(1, 0, 0, 32, 32)  #приравниваем для удобства и ещё для чегото

enemy = Enemy(0, 0, 0, 32, 32)
enemies = []
enemies.append(enemy)


def update():  #движение + обновление + ии
    player.update()   #обновление объекта игрока

    if pyxel.btn(pyxel.KEY_SPACE): #если жмали пробел -> создаем и добавляем в список объект пульки
        bullets.append(Bullet(player.x, player.y, 2, 0, 0, 10, 10))

    enemdel = -1  #кого удалить из врагов (индекс)
    bulldel = -1 #какую пульку удалить
    for i in range(len(bullets)):  #проход по массиву пулек
        bullets[i].update()
        if bullets[i].y < 0:  # тут проверяем на уход за экран
            bulldel = i

        for q in range(len(enemies)):# проход по массиву врагов
            if collision(bullets[i], enemies[q]):# узнаем, что в кого то попало
                enemdel = q
                print("впопудание", bullets[i].x, bullets[i].y, enemies[q].y, enemies[q].x, enemies[q].h, enemies[q].w)
                enemy.health -= 1
    if enemy.health == 0 or enemy.health < 0:
        if enemdel >= 0:
            enemies.pop(enemdel)

    if bulldel != -1:  # здесь удаление пуль из масива
        bullets.pop(bulldel)


    for e in enemies:
        e.update()


def draw():  # отрисовка всего
    pyxel.cls(0)
#    pyxel.circ(enemy.x, enemy.y, 4,  pyxel.COLOR_ORANGE)
    pyxel.blt(player.x, player.y, *player.img_link, 0)
    for bullet in bullets:
        pyxel.blt(bullet.x, bullet.y - 18, *bullet.img_link, 0)
    if len(enemies) != 0:

        pyxel.blt(enemies[0].x, enemies[0].y, *enemies[0].img_link, 0)


pyxel.run(update, draw)
