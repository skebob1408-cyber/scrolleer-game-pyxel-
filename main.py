import pyxel

import ztarz
from player import Player
from bullet import Bullet
from enemy import Enemy
from my_function import collision  # импорты + переменные и не 1 масив

HEIGHT = 180
WIDTH = 240
pyxel.init(HEIGHT, WIDTH)  # инициация высоты и ширины
pyxel.load("my_resource.pyxres")  # загружаем картинку

# Состояния экранов и настройки кнопок меню
SCENE_MENU = 0
SCENE_GAME = 1
SCENE_AUTHOR = 2
scene = SCENE_MENU

BTN_PLAY = (60, 80, 60, 16, "PLAY")      # (x, y, ширина, высота, текст)
BTN_AUTHOR = (60, 105, 60, 16, "AUTHOR")
BTN_EXIT = (60, 130, 60, 16, "EXIT")

player = Player(1, 0, 0, 15, 15, 3)  # приравниваем для удобства и ещё для чегото
player.w = player.img_link[3]
player.h = player.img_link[4]

stars = ztarz.Stars
delete = []
cargo200 = []
enemies = []
starry_sky = []
bullets = []
enemy_bullets = []
app = []
pyxel.mouse(True)
for s in range(50):
    starry_sky.append(stars())
for s in range(4):
    enemies.append(Enemy(0, 0, 0, 16, 16, 4, 4))


def reset_game():
    global player, enemies, bullets, enemy_bullets
    player = Player(1, 0, 0, 15, 15, 3)
    player.w = player.img_link[3]
    player.h = player.img_link[4]
    bullets.clear()
    enemy_bullets.clear()
    enemies.clear()
    for s in range(5):
        enemies.append(Enemy(0, 0, 0, 16, 16, 4, 4))


#  Вспомогательные функции для кнопок
def check_click(btn):
    x, y, w, h, _ = btn
    return (x <= pyxel.mouse_x <= x + w and
            y <= pyxel.mouse_y <= y + h and
            pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT))


def draw_btn(btn, color=3, hover_color=11):

    x, y, w, h, text = btn
    is_hover = (x <= pyxel.mouse_x <= x + w and y <= pyxel.mouse_y <= y + h)
    pyxel.rect(x, y, w, h, hover_color if is_hover else color)
    pyxel.rectb(x, y, w, h, 7)
    pyxel.text(x + (w - len(text) * 4) // 2, y + (h - 5) // 2, text, 7)


def update():  # движение + обновление + ии

    global scene

    # Логика меню
    if scene == SCENE_MENU:
        if check_click(BTN_PLAY):
            reset_game()
            scene = SCENE_GAME
        elif check_click(BTN_AUTHOR):
            scene = SCENE_AUTHOR
        elif check_click(BTN_EXIT):
            pyxel.quit()
        return

    if scene == SCENE_AUTHOR:
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) or pyxel.btnp(pyxel.KEY_M):
            scene = SCENE_MENU
        return

    if pyxel.btnp(pyxel.KEY_M):  # Выход из игры обратно в меню по клавише M
        scene = SCENE_MENU

    for star in starry_sky:  # двигаем звезды
        star.update()

    player.update()  # обновление объекта игрока

    if pyxel.btnp(pyxel.KEY_SPACE):  # если нажимали пробел -> создаем и добавляем в список объект пульки

        bullets.append(Bullet(player.x, player.y, 2, 0, 0, 10, 10))

    enemdel = -1  # кого удалить из врагов (индекс)
    bulldel = -1  # какую пульку удалить

    for i in range(len(bullets)):  # проход по массиву пулек
        bullets[i].update()
        hit = False

        if bullets[i].y < 0:  # тут проверяем на уход за экран
            bulldel = i
        for q in range(len(enemies)):  # проход по массиву врагов
            # Проверяем коллизию, только если враг ЕЩЕ ЖИВ
            if not enemies[q].is_dead and collision(bullets[i], enemies[q]):
                print("попадание", bullets[i].x, bullets[i].y, enemies[q].y, enemies[q].x, enemies[q].h, enemies[q].w)
                enemies[q].health -= 1
                print(q, "q")
                print(enemies[q].health)
                hit = True

                if enemies[q].health <= 0:
                    enemies[q].death(0, 16, 0, 16, 16)

                    enemies[q].live_cycle -= 1

        if hit:
            bulldel = i

    # Проверяем таймеры смерти для врагов
    for q in range(len(enemies)):
        if enemies[q].is_dead:
            # Если с момента смерти прошло больше 60 кд (debris_duration)
            if pyxel.frame_count - enemies[q].death_frame > enemies[q].debris_duration:
                enemdel = q

    if enemdel != -1:   # окончательное удаление из массива после 60 кадров
        enemies.pop(enemdel)

    if bulldel != -1:  # здесь удаление пуль из масива
        bullets.pop(bulldel)

    for e in enemies:
        e.update()
        if not e.is_dead and pyxel.frame_count % 60 == 0:
            eb = Bullet(e.x, e.y, 2, 0, 0, 10, 10)
            eb.speed = -10
            enemy_bullets.append(eb)

    eb_del = -1
    for i in range(len(enemy_bullets)):
        enemy_bullets[i].update()

        if enemy_bullets[i].y > WIDTH:  # улетела за нижнюю границу экрана
            eb_del = i
        elif player.health > 0 and collision(enemy_bullets[i], player):  # попадание по игроку
            print("Попадание в игрока!")
            player.health -= 1
            print("ХП игрока:", player.health)
            eb_del = i

            if player.health <= 0:
                print("Игрок погиб!")
                scene = SCENE_MENU

    if eb_del != -1:
        enemy_bullets.pop(eb_del)


def draw():    # отрисовка всего

    pyxel.cls(0)

    #  Отрисовка меню и экрана автора
    if scene == SCENE_MENU:
        draw_btn(BTN_PLAY)
        draw_btn(BTN_AUTHOR)
        draw_btn(BTN_EXIT, color=8, hover_color=2)
        return

    if scene == SCENE_AUTHOR:
        pyxel.text(60, 100, "AUTHOR: Sergey", 7)
        pyxel.text(45, 120, "Click or M to menu", 6)
        return

    for star in starry_sky:
        pyxel.blt(star.x, star.y, *star.img_link, 0)
    pyxel.blt(player.x, player.y, *player.img_link, 0)
    for bullet in bullets:
        pyxel.blt(bullet.x, bullet.y - 18, *bullet.img_link, 0)
    for eb in enemy_bullets:
        pyxel.blt(eb.x, eb.y, *eb.img_link, 0)
    for o in range(len(enemies)):
        if len(enemies) != 0:
            pyxel.blt(enemies[o].x, enemies[o].y, *enemies[o].img_link, 0)

    pyxel.text(5, 5, f"HP: {player.health}", 7)


pyxel.run(update, draw)
#        eb_del = -1
#            for i in range(len(enemy_bullets)):
#               enemy_bullets[i].update()
#                        if enemy_bullets[i].y > WIDTH:  # улетела за нижнюю границу
#
#         elif collision(enemy_bullets[i], player):  # попадание
#             print("Попадание в игрока")
#             player.health -= 1
#             eb_del = i
