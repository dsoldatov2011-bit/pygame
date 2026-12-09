import pygame as pg
import random

FPS = 60
WIDTH, HEIGHT = 600, 500
WHITE = (255, 255, 255)
RED = (255, 0, 0)
r = 30
center = random.randint(0, WIDTH - r), random.randint(0, HEIGHT - r)
center1 = center[0] + r, center[1] + r

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
screen.fill(WHITE)  # белый фон
pg.display.set_caption("Игра")
clock = pg.time.Clock()

pg.display.update()  # запускаем, чтобы отрисовать фон

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    pg.draw.circle(screen, RED, center, r)
    pressed = pg.mouse.get_pressed()

    if pressed[1]:
        current_pos = pg.mouse.get_pos()
            center = random.randint(0, WIDTH - r), random.randint(0, HEIGHT - r)
            screen.fill(WHITE)
            pg.draw.circle(screen, RED, center, r)
            continue
    screen.fill(WHITE)
    pg.display.update()
