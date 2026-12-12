import pygame as pg
import random

FPS = 120
WIDTH, HEIGHT = 600, 500
WHITE = (255, 255, 255)
RED = (255, 0, 0)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
screen.fill(WHITE)  # белый фон
pg.display.set_caption("Игра")
clock = pg.time.Clock()

r = 30
centerx = random.randint(r, WIDTH - r)
centery = random.randint(r, HEIGHT - r)

pg.display.update()  # запускаем, чтобы отрисовать фон

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
        elif event.type == pg.MOUSEBUTTONDOWN and event.button in (4,5):
            dist = ((centerx - event.pos[0]) ** 2 + (centery - event.pos[1]) ** 2) ** 0.5
            if event.button == 4:
                if dist <= r:
                    if 10 < r < 100:
                        r -= 2
            if event.button == 5:
                if dist <= r:
                    if r < 90:
                        r += 2

    if not flag_play:
        break



    pressed = pg.mouse.get_pressed()

    if pressed[1]:
        current_pos = pg.mouse.get_pos()
        dist = ((current_pos[0] - centerx) ** 2 + (current_pos[1] - centery) ** 2) ** 0.5
        if dist <= r:
            centerx = random.randint(r, WIDTH - r)
            centery = random.randint(r, HEIGHT - r)
            r = 30
    elif pressed[0]:
        current_pos = pg.mouse.get_pos()
        dist = ((current_pos[0] - centerx) ** 2 + (current_pos[1] - centery) ** 2) ** 0.5
        if dist <= r:
            if r < 90:
                r += 2
    elif pressed[2]:
        current_pos = pg.mouse.get_pos()
        dist = ((current_pos[0] - centerx) ** 2 + (current_pos[1] - centery) ** 2) ** 0.5
        if dist <= r:
            if 10 < r < 100:
                r -= 2

    screen.fill(WHITE)
    pg.draw.circle(screen, RED, (centerx, centery), r)
    pg.display.update()
