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
color1 = random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Игра")
clock = pg.time.Clock()

background = pg.Surface(screen.get_size())
background.fill(BLACK)
pg.draw.rect(background, GREY, (0, 1 / 4 * HEIGHT, WIDTH, 1 / 6 * HEIGHT))
pg.draw.rect(background, GREY, (0, 2 / 4 * HEIGHT, WIDTH, 1 / 6 * HEIGHT))

sharik1 = pg.Surface((WIDTH_sharik, HEIGHT_sharik), pg.SRCALPHA)
sharik1.fill((*BLACK, 0))
r1 = random.randint(10, 20)
sharik_x1 = 0 + r1
sharik_y1 = HEIGHT_sharik / 2 + 2 * r1

pg.draw.circle(sharik1, (*color1, 113) , (sharik_x1, sharik_y1), r1)

sharik = pg.Surface((WIDTH_sharik, HEIGHT_sharik), pg.SRCALPHA)
sharik.fill((*BLACK, 0))
r = random.randint(10, 20)
sharik_x = 0 + r
sharik_y = HEIGHT_sharik / 2 + 2 * r
speed = 3
speed1 = 6

pg.draw.circle(sharik, (*color, 113) , (sharik_x, sharik_y), r)

screen.blit(background, (0, 0))  # наносим первым слоем
screen.blit(sharik, (sharik_x, sharik_y))  # наносим вторым слоем
screen.blit(sharik1, (sharik_x1, sharik_y1))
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

    if sharik_x  < 0 - WIDTH_sharik:
        sharik_x = 0 - WIDTH_sharik
        sharik_y = 1 / 4 * HEIGHT - 2 * r
        speed = -speed
    elif sharik_x > WIDTH:
        sharik_x = WIDTH
        sharik_y = 2 / 4 * HEIGHT - 2 * r
        speed = -speed

    if sharik_x1  < 0 - WIDTH_sharik:
        sharik_x1 = 0 - WIDTH_sharik
        sharik_y1 = 1 / 4 * HEIGHT - 2 * r1
        speed1 = -speed1
    elif sharik_x1 > WIDTH:
        sharik_x1 = WIDTH
        sharik_y1 = 2 / 4 * HEIGHT - 2 * r1
        speed1 = -speed1



    sharik_x += speed
    sharik_x1 += speed1

    screen.blit(background, (0, 0))  # наносим первым слоем
    screen.blit(sharik, (sharik_x, sharik_y))  # наносим вторым слоем
    screen.blit(sharik1, (sharik_x1, sharik_y1))
    pg.display.update()  # обновляем окно
