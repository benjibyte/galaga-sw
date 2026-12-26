import pygame
import random
from assets import *
from topdown_player_movement import *

# Constants
WIDTH = 320
HEIGHT = 180
SCALE = 2
TILE_SIZE = 16
SCREEN_COLOR = (23, 26, 38)

PLAYER_SPEED = 180
MAX_LAZERS = 8
LAZER_SPEED = 300

# Enemy Grid
COL = 8
START_X, START_Y = 96, 16
STEP_X, STEP_Y = 16, 16
STAGE_1 = (
    "B......B" # Large string containing wave/stage data for enemies. 8x4 grid. 32 total
    "B.BBBB.B"
    "B..BB..B"
    "........"
)
STAGE_2 = (
    "B.B..B.B" # Large string containing wave/stage data for enemies. 8x4 grid. 32 total
    "B.BBBB.B"
    "BB.BB.BB"
    "...BB..."
)
CENTER_COL = (COL - 1) / 2.0
RIGHT_BOUND = 304
LEFT_BOUND = 16
enemy_direction = 1 # postive 1 for right, and negative one for left
enemy_speed = 1


# Pygame settings
pygame.init()
    # Scaled game window
screen_window = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
    # The pixel art canvas
canvas = pygame.Surface((WIDTH, HEIGHT))
clock = pygame.time.Clock()
time_elapsed = 0.0
# TODO Make a score variable and change STAGES at certain scores



# Setup optional GamePad Controls, otherwise controls are the Arrow Keys and Z, X
# (geared towards Xbox, 8bitdo pro v3, and trimUI brick)


# Load assets
spritesheet = load_spritesheet("assets/galaga-spritesheet.png", SPRITE_ATLAS, scale=1)
player_surface = spritesheet["player"][0]
player_lazer_surface_frames = spritesheet["player_lazer"]

explosion_surface_frames = spritesheet["explosion"]

enemy_surface = spritesheet["enemy"][0] # frame 0 of enemy spritesheet
enemy_lazer_surface_frames = spritesheet["enemy_lazer"] # TODO Fully animate the enemy lazer sprite
# TODO Upload Death Star Stage background and reset LEFT and RIGHT bounds to be within it.


# Create logic
    # Players and their lazers
player_lazers = []
player_data = { # This is what I will manipulate to change the game logic "enemy1_data", "lazer3_data" etc...
    "x": 144.0,
    "y": 144.0, # These need to be stored as floats for sprite rendering purposes
    "surface": player_surface,
    "lazers": player_lazers
}
player_lazers = [
    {
        "x": player_data["x"],
        "y": player_data["y"],
        "frame": 0,
        "collided": False,
        "active": False,
        "surface": player_lazer_surface_frames,
        "object": player_lazer_surface_frames[0].get_rect(topleft=(player_data["x"], player_data["y"])),
        # Start the lazer's collision at the player
        "speed": LAZER_SPEED
    }
    for _ in range(MAX_LAZERS) # List comprehension for the win!
]
def fire(control=pygame.K_SPACE) -> bool: # Firing a lazer logic
    if pygame.key.get_just_pressed()[control]:
        print("fire")
        # spawn a lazer
        for lazer in player_lazers: # Look for the first non active lazer in the list
            if lazer["active"] == False:
                lazer["active"] = True
                lazer["x"] = player_box.x
                break
            else:
                continue
        return False # return false otherwise so we don't spam more lazer sprites than
                     # there are lazer objects in the game loop.


    # Enemies and their lazers
current_stage = STAGE_1
enemies = []
for index, char in enumerate(current_stage):
    if char == ".":
        continue # Skip if an empty

    row, col = divmod(index, COL)
    if char == "B":
        enemies.append(
            {
                "type": char,
                "col": col,
                "row": row,
                "x": START_X + col * STEP_X,
                "y": START_Y + row * STEP_Y,
                "state": "formation",
                "alive": True,
                "surface": enemy_surface,
                "object": enemy_surface.get_rect()
            }
        )

    # Lazer time!
enemy_lazers = [
    {
        "x": (enemy := random.choice(enemies))["x"],
        "y": enemy["y"],
        "frame": 0,
        "collided": False,
        "active": False,
        "surface": enemy_lazer_surface_frames,
        "speed": LAZER_SPEED
    }
    for _ in range(MAX_LAZERS) # List comprehension for the win!
]

player_box = pygame.Rect(player_data["x"], player_data["y"], TILE_SIZE, TILE_SIZE)

# GAME LOOP
running = True
while running:
    # Define frame dependant variables
    delta = clock.tick(60) / 1000.0


    # Quit
    for event in pygame.event.get():

        # Force Quit game
        if event.type == pygame.QUIT:
            running = False

    # Update game logic

        # Player's direction, the data and then map data onto the collision box and render
        # sprite at the box's location
    direction = get_movement(allow_y=False, allow_diagonal=False)
    player_data["x"] += direction.x * PLAYER_SPEED * delta
    player_box.x = round(player_data["x"])

        # Fire Lazer
    fire(pygame.K_SPACE)
    for lazer in player_lazers:
        if lazer["active"] == True:

            lazer["y"] -= lazer["speed"] * delta
            lazer["object"].topleft = (lazer["x"], lazer["y"])
            # update the lazer's collision detection box

        # Enemy logic
    for enemy in enemies:
        if enemy["alive"] and enemy["x"] > LEFT_BOUND:
            enemy["x"] += enemy_direction * enemy_speed
        else:
            enemy_direction = 1

        if enemy["alive"] and enemy["x"] < RIGHT_BOUND:
            enemy["x"] += enemy_direction * enemy_speed
        else:
            enemy_direction = -1



    # update game level 1 -> 2, 2 -> 3, 3 -> BATTLE_STATION
    if len(enemies) <= 0 and current_stage == STAGE_1:
        current_stage = STAGE_2


    # Draw assets right here
    canvas.fill(SCREEN_COLOR)
        # Player
    canvas.blit(player_surface, player_box)
        # Lazers
    for lazer in player_lazers:

        if lazer["active"] == True:
            current_frame = lazer["frame"]
            canvas.blit(lazer["surface"][current_frame], (lazer["x"], lazer["y"]))

        if lazer["y"] < 0:
            lazer["alive"] = False
            lazer["active"] = False
            lazer["x"] = -16 # Put the lazer away off screen until next use
            lazer["y"] = 16
            continue

        # Check for any enemy collision
        for enemy in enemies:
            if enemy["alive"] and lazer["box"].colliderect(enemy["object"]):


        # Enemies
    for enemy in enemies:
        if enemy["alive"]:
            # Draw them at x and y
            enemy["object"].x = enemy["x"]
            enemy["object"].y = enemy["y"]
            canvas.blit(enemy["surface"], enemy["object"])
        # TODO if a lazer is touching an enemy, set it's alive to false, and increase score

    # Render Canvas and all assets scaled onto the game window
    pygame.transform.scale(canvas, screen_window.get_size(), screen_window)

    for lazer in enemy_lazers:
        pass

    pygame.display.flip()
    clock.tick(60)
pygame.quit()

