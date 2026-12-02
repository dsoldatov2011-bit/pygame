import pygame as pg
import random

FPS = 60
WIDTH, HEIGHT = 600, 500
MINT = (230, 254, 212)
ORANGE = (255, 150, 100)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Игра")
clock = pg.time.Clock()

# до начала игрового цикла отображаем объекты:
# координаты центра круга
x, y = WIDTH / 2, HEIGHT / 2  # координаты центра круга
r = 30  # радиус круга
sc = 0
color = ORANGE
pg.draw.circle(screen, color, (x, y), r)  # рисуем круг
pg.display.update()  # обновляем окно

flag_play = True
while flag_play:
    clock.tick(FPS)
    sc += 1

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    # изменение состояний объектов:
    keys = pg.key.get_pressed()
    if keys[pg.K_LEFT]:
        x -= 30
    if keys[pg.K_RIGHT]:
        x += 30
    if keys[pg.K_UP]:
        y -= 30
    if keys[pg.K_DOWN]:
        y += 30
    if keys[pg.K_SPACE]:
        if sc >= 10:
            a = random.randint(0, 255)
            b = random.randint(0, 255)
            c = random.randint(0, 255)
            color = (a, b, c)
            sc = 0

    if x - r < 0:
        x = r
    if x + r > WIDTH:
        x = WIDTH - r
    if y - r < 0:
        y = r
    if y + r > HEIGHT:
        y = HEIGHT - r

    screen.fill(MINT)  # заливаем фон, стирая предыдущий круг
    pg.draw.circle(screen, color, (x, y), r)  # рисуем новый, сдвинутый круг

    pg.display.update()  # обновляем окно
