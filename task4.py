import pygame as pg
import random

FPS = 60
WIDTH, HEIGHT = 600, 500
WIDTH_sharik, HEIGHT_sharik = 100, 100
MINT = (230, 254, 212)
ORANGE = (255, 150, 100)
BLACK = (0, 0, 0)
GREY = (128, 128, 128)
color = random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Игра")
clock = pg.time.Clock()

background = pg.Surface(screen.get_size())
background.fill(BLACK)
pg.draw.rect(background, GREY, (0, 1 / 4 * HEIGHT, WIDTH, 1 / 6 * HEIGHT))
pg.draw.rect(background, GREY, (0, 2 / 4 * HEIGHT, WIDTH, 1 / 6 * HEIGHT))

sharik = pg.Surface((WIDTH_sharik, HEIGHT_sharik), pg.SRCALPHA)
sharik.fill((*BLACK, 0))
pg.draw.circle(sharik, (*color, 113) , (WIDTH_sharik / 2, HEIGHT_sharik / 2), random.randint(5, 50))
sharik_x = 0
sharik_y = 1 / 4 * HEIGHT
screen.blit(background, (0, 0))  # наносим первым слоем
screen.blit(sharik, (sharik_x, sharik_y))  # наносим вторым слоем
pg.display.update()  # обновляем окно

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


    pg.display.update()  # обновляем окно
