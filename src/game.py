import pygame
from assets import *

WIDTH = 320
HEIGHT = 180 
SCALE = 3
TILE_SIZE = 16

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED | pygame.RESIZABLE)
clock = pygame.time.Clock()

# Load assets
spritesheet = load_spritesheet("player", SPRITE_ATLAS, scale=3)

player_sprite = spritesheet["player"][0]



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

