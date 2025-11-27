import pygame
import random

pygame.init()

# Dimensiuni ecran
latime = 600
inaltime = 400
ecran = pygame.display.set_mode((latime, inaltime))
pygame.display.set_caption("Snake Game")

# Culori
alb = (255, 255, 255)
negru = (0, 0, 0)
rosu = (213, 50, 80)
verde = (0, 255, 0)

block_size = 10
viteza = 15
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 25)

def mesaj(msg, culoare):
    text = font.render(msg, True, culoare)
    ecran.blit(text, [latime/6, inaltime/3])

def joc():
    game_over = False
    game_close = False

    x = latime / 2
    y = inaltime / 2

    dx = 0
    dy = 0

    corp = []
    lungime = 1

    mancare_x = round(random.randrange(0, latime - block_size) / 10.0) * 10.0
    mancare_y = round(random.randrange(0, inaltime - block_size) / 10.0) * 10.0

    while not game_over:
        while game_close:
            ecran.fill(negru)
            mesaj("Ai pierdut! Apasa C pentru restart sau Q pentru iesire", rosu)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        joc()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -block_size
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = block_size
                    dy = 0
                elif event.key == pygame.K_UP:
                    dy = -block_size
                    dx = 0
                elif event.key == pygame.K_DOWN:
                    dy = block_size
                    dx = 0

        x += dx
        y += dy

        if x >= latime or x < 0 or y >= inaltime or y < 0:
            game_close = True

        ecran.fill(negru)
        pygame.draw.rect(ecran, verde, [mancare_x, mancare_y, block_size, block_size])

        cap = [x, y]
        corp.append(cap)

        if len(corp) > lungime:
            del corp[0]

        for segment in corp[:-1]:
            if segment == cap:
                game_close = True

        for segment in corp:
            pygame.draw.rect(ecran, alb, [segment[0], segment[1], block_size, block_size])

        pygame.display.update()

        if x == mancare_x and y == mancare_y:
            mancare_x = round(random.randrange(0, latime - block_size) / 10.0) * 10.0
            mancare_y = round(random.randrange(0, inaltime - block_size) / 10.0) * 10.0
            lungime += 1

        clock.tick(viteza)

    pygame.quit()
    quit()

joc()
