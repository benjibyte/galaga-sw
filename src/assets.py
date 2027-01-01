import pygame 

# X and Y cords for the spritesheet (top left corner of each sprite)
PLAYER_RED_SPRITE_X = 0
PLAYER_RED_SPRITE_Y = 0

PLAYER_BLUE_SPRITE_X = 144
PLAYER_BLUE_SPRITE_Y = 16

PLAYER_LAZER_SPRITE_X = (32, 48, 64) # The Lazers have multiple frames so we store multiple X's
PLAYER_LAZER_SPRITE_Y = 0 # The Lazer frames are all on one row.
PLAYER_MISSLE_SPRITE_X = (80, 96, 112)
PLAYER_MISSLE_SPRITE_Y = 0

WEAPON_LAZER_X = 80
WEAPON_LAZER_Y = 16

WEAPON_MISSLE_X = 96
WEAPON_MISSLE_Y = 16

WEAPON_EMPTY_X = 112
WEAPON_EMPTY_Y = 16

HEALTH_PACK_X = 128
HEALTH_PACK_Y = 16


ENEMY_SPRITE_X = 16
ENEMY_SPRITE_Y = 0
ENEMY_LAZER_SPRITE_X = (128, 144)
ENEMY_LAZER_SPRITE_Y = 0 # These frames are also on one row

EXPLOSION_X = (0, 16, 32, 48, 64)
EXPLOSION_Y = 16

# Player Explosion is 32x, not 16--so remember to center it!
PLAYER_EXPLOSION_X = (0, 32, 64, 96, 128)
PLAYER_EXPLOSION_Y = 32


TILE_SIZE = 16

SPRITE_ATLAS = { # Tuple per frame
    "player": [(PLAYER_SPRITE_X, PLAYER_SPRITE_Y, TILE_SIZE, TILE_SIZE)], 
    "enemy": [(ENEMY_SPRITE_X, ENEMY_SPRITE_Y, TILE_SIZE, TILE_SIZE)],
    "player_lazer": [
        (PLAYER_LAZER_SPRITE_X[0], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE), # frame 1
        (PLAYER_LAZER_SPRITE_X[1], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),
        (PLAYER_LAZER_SPRITE_X[2], PLAYER_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),
        
        ],
    "player_missle": [
        ()
        ]
    "enemy_lazer": [
        (ENEMY_LAZER_SPRITE_X[0], ENEMY_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE),# FRAME 1
        (ENEMY_LAZER_SPRITE_X[1], ENEMY_LAZER_SPRITE_Y, TILE_SIZE, TILE_SIZE)
    ],
    "explosion": [
        (EXPLOSION_X[0], EXPLOSION_Y, TILE_SIZE, TILE_SIZE),
        (EXPLOSION_X[1], EXPLOSION_Y, TILE_SIZE, TILE_SIZE),
        (EXPLOSION_X[2], EXPLOSION_Y, TILE_SIZE, TILE_SIZE),
        (EXPLOSION_X[3], EXPLOSION_Y, TILE_SIZE, TILE_SIZE),
        (EXPLOSION_X[4], EXPLOSION_Y, TILE_SIZE, TILE_SIZE)
    ]
}


def load_spritesheet(path, atlas, scale=3):
    spritesheet = pygame.image.load(path).convert_alpha()
    sprites = {}

    for name, frames in atlas.items():
        sprites[name] = []
        for x, y, w, h in frames:
            cut = spritesheet.subsurface((x, y, w, h))
            scaled = pygame.transform.scale(cut, (w * scale, h * scale))
            sprites[name].append(scaled)

    return sprites


""" # Pasted example from a google gemini search on researching rendering sprites in pygame
# Static or single-frame lookup
player_surf = sprites["player"][0]

# Dynamic entity lookup (works for 1 frame or many)
current_surf = sprites[shot["type"]][shot["frame"]]

"""

