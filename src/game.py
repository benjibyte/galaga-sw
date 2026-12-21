import pygame

WIDTH = 320
HEIGHT = 180 
SCALE = 3

pygame.init()
screen = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))

clock = pygame.time.Clock()
running = True

while running:

    # Quit
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    pygame.display.flip()
    clock.tick(60)
pygame.quit()

