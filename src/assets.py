import pygame 

PLAYER_SPRITE_X = 0
PLAYER_SPRITE_Y = 0
PLAYER_LAZER_SPRITE_X = (32, 48, 64, 80, 96) # The Lazers have multiple frames so we store multiple X's
PLAYER_LAZER_SPRITE_Y = 0 # The Lazer frames are all on one row.

ENEMY_SPRITE_X = 16
ENEMY_SPRITE_Y = 0

TILE_SIZE = 16

SPRITE_ATLAS = { # Tuple per frame
    "player": [(PLAYER_SPRITE_X, PLAYER_SPRITE_Y, TILE_SIZE, TILE_SIZE)], 
    "enemy": [(ENEMY_SPRITE_X, ENEMY_SPRITE_Y, TILE_SIZE, TILE_SIZE)],
    "player_lazer": [
        (PLAYER_LAZER_SPRITE_X[0], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE), # frame 1
        (PLAYER_LAZER_SPRITE_X[1], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),
        (PLAYER_LAZER_SPRITE_X[2], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),
        (PLAYER_LAZER_SPRITE_X[3], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),
        (PLAYER_LAZER_SPRITE_X[4], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),
        ]
}


def load_spritesheet(path, atlas, scale=3):
    spritesheet = pygame.image.load(path).convert_alpha()
    sprites = {}

    for name, frames in atlas.items():
        sprites[name] = []
        for x, y, w, h in frames:
            cut = spritesheet.subsurface.pygame.Rect(cut, (x, y, w, h))
            scaled = pygame.transform.scale(cut, (w * scale, h * scale))
            sprites[name].append(scaled)

    return sprites


""" # Pasted example from a google gemini search on researching rendering sprites in pygame
# Static or single-frame lookup
player_surf = sprites["player"][0]

# Dynamic entity lookup (works for 1 frame or many)
current_surf = sprites[shot["type"]][shot["frame"]]

"""

