import pygame
import random
import math

from assets import *
from topdown_player_movement import *

# Constants
WIDTH = 320
HEIGHT = 180
SCALE = 2
TILE_SIZE = 16
SCREEN_COLOR = (23, 26, 38)
ANIMATION_SPEED = 15

PLAYER_SPEED = 180
MAX_LAZERS = 3
ENEMY_LAZER_SPEED = 110
LAZER_SPEED = 300

# Enemy Grid
COL = 8
START_X, START_Y = 96, 16
STEP_X, STEP_Y = 16, 16
STAGE_1 = (
    "B.B.B.B." # Large string containing wave/stage data for enemies. 8x4 grid. 32 total
    ".B.B.B.B"
    "B.B.B.B."
    ".B.B.B.B"
)
STAGE_2 = (
    "B.B..B.B" # Large string containing wave/stage data for enemies. 8x4 grid. 32 total
    "B.BBBB.B"
    "BB.BB.BB"
    "...BB..."
)
CENTER_COL = (COL - 1) / 2.0
RIGHT_BOUND = 255
LEFT_BOUND = 48
enemy_direction = 1 # postive 1 for right, and negative one for left
enemy_speed = 1
enemy_return_speed = 110
grid_offset_x = 0.0
ENEMY_SPEED = 45.0
score = 0
scroll = 0
scroll_speed = 2

# Pygame settings
pygame.init()
pygame.mixer.init()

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
# The below is the backgroud, separate from the above spritesheet
background = pygame.image.load("assets/battle-station-background.png").convert()
player_surface = spritesheet["player"][0]
player_lazer_surface_frames = spritesheet["player_lazer"]
explosion_surface_frames = spritesheet["explosion"]
enemy_surface = spritesheet["enemy"][0] # frame 0 of enemy spritesheet
enemy_lazer_surface_frames = spritesheet["enemy_lazer"] # TODO Fully animate the enemy lazer sprite
tiles_scroll = math.ceil(HEIGHT / background.get_height() + 1)

    # Load music and sound efffects
explode_sound = pygame.mixer.Sound("assets/8bit_bomb_explosion.wav") 

# Create logic
    # Players and their lazers
player_lazers = []
player_data = { # This is what I will manipulate to change the game logic "enemy1_data", "lazer3_data" etc...
    "x": 144.0,
    "y": 144.0, # These need to be stored as floats for sprite rendering purposes
    "surface": player_surface,
    "lazers": player_lazers,
    "alive": True,
    "exploding_state": False,
    "exploding_timer": 0.0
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
    if pygame.key.get_just_pressed()[control] and player_data["alive"] == True:
        # spawn a lazer

        for lazer in player_lazers: # Look for the first non active lazer in the list
            if lazer["active"] == False:
                lazer["active"] = True
                lazer["x"] = player_box.x
                lazer["y"] = player_box.y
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
                "x": float(START_X + col * STEP_X),
                "y": float(START_Y + row * STEP_Y),
                "home_x": float(START_X + col * STEP_X),
                "home_y": float(START_Y + row * STEP_Y),
                "state": "formation", # "swooping" or "returning" 
                "swoop_t": 0.0,
                "alive": True,
                "surface": enemy_surface,
                "exploding_state": False,
                "exploding_timer": 0.0,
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
        "object": enemy_lazer_surface_frames[0].get_rect(topleft=(player_data["x"], player_data["y"])),
        "speed": ENEMY_LAZER_SPEED
    }
    for _ in range(MAX_LAZERS) # List comprehension for the win!
]
# enemy shooting timers since there is no "fire" function for the enemies
enemy_shoot_timer = 0.0
ENEMY_SHOOT_DELAY = 1.0
swoop_timer = 0.0
SWOOP_DELAY = 3.0
swoop_freq = 2
swoop_amp = 30
swoop_stretch = 70
swoop_distance = 160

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

    if (player_data["alive"] and player_data["x"] >= LEFT_BOUND) and direction.x == -1:
        player_data["x"] += direction.x * PLAYER_SPEED * delta
    elif (player_data["alive"] and player_data["x"] <= RIGHT_BOUND) and direction.x == 1:
        player_data["x"] += direction.x * PLAYER_SPEED * delta

    player_box.x = round(player_data["x"])

        # Fire Player Lazer
    fire(pygame.K_SPACE)
    for lazer in player_lazers:
        if lazer["active"] == True:

            lazer["y"] -= lazer["speed"] * delta
            lazer["object"].topleft = (lazer["x"], lazer["y"])
            # update the lazer's collision detection box

    # Player If Hit
    if player_data["exploding_state"]:
        player_data["exploding_timer"] += delta * 15 # fps
        if int(player_data["exploding_timer"]) >= len(explosion_surface_frames):
            player_data["exploding_state"] = False


    # Move entire formation of enemies
    grid_offset_x += enemy_direction * ENEMY_SPEED * delta
    
    # bounce back and forth
    in_formation = [e for e in enemies if e["alive"] and e["state"] == "formation"]
    if in_formation:
        leftmost = min(e["home_x"] + grid_offset_x for e in in_formation)
        rightmost = max(e["home_x"] + grid_offset_x for e in in_formation)
        if leftmost <= LEFT_BOUND:
            enemy_direction = 1
        elif rightmost >= RIGHT_BOUND:
            enemy_direction = -1


    # Trigger enemy swoop
    swoop_timer += delta
    if swoop_timer >= SWOOP_DELAY:
        swoop_timer = 0.0
        if in_formation:
            diver = random.choice(in_formation)
            diver["state"] = "swooping"
            diver["swoop_t"] = 0.0


    # Update enemy positions
    hit_wall = False
    for enemy in enemies:
        if enemy["alive"]:
            # always shift enemy originap spot in formation
            target_x = enemy["home_x"] + grid_offset_x
            target_y = enemy["home_y"]


            if enemy["state"] == "formation":
                enemy["x"] = target_x
                enemy["y"] = target_y

            elif enemy["state"] == "swooping":
                enemy["swoop_t"] += delta
                enemy["x"] = target_x + math.sin(enemy["swoop_t"] * swoop_freq) * swoop_amp # 5, and 20, are the frequency, and the amplitude respectively
                enemy["y"] += swoop_stretch * delta
                if enemy["y"] >= swoop_distance:
                    enemy["state"] = "returning"

            elif enemy["state"] == "returning":
                # smoothly interpolate and scoot the enemy back to it's rigid formation position
                dx = target_x - enemy["x"]
                dy = target_y - enemy["y"]
                dist = math.hypot(dx, dy)

                if dist < 3.0:
                    enemy["x"] = target_x
                    enemy["y"] = target_y
                    enemy["state"] = "formation"
                else:
                    enemy["x"] += (dx / dist) * enemy_return_speed * delta
                    enemy["y"] += (dy / dist) * enemy_return_speed * delta

            enemy["object"].x = round(enemy["x"])
            enemy["object"].y = round(enemy["y"])
        

        elif enemy["exploding_state"]:
            enemy["exploding_timer"] += delta * 15 # 15 FPS explosion speed
            if int(enemy["exploding_timer"]) >= len(explosion_surface_frames):
                enemy["exploding_state"] = False
    if hit_wall:
        enemy_direction *= -1


        # Enemy Shoot logic
    enemy_shoot_timer += delta
    if enemy_shoot_timer >= ENEMY_SHOOT_DELAY:
        enemy_shoot_timer = 0.0
        alive_enemies = [e for e in enemies if e["alive"]]
        if alive_enemies:
            shooter = random.choice(alive_enemies)
            for lazer in enemy_lazers:
                if not lazer["active"]:
                    lazer["active"] = True
                    lazer["x"] = shooter["x"]
                    lazer["y"] = shooter["y"]
                    lazer["object"].topleft = (shooter["x"], shooter["y"])
                    break
    for lazer in enemy_lazers:
        if lazer["active"]:
            lazer["y"] += lazer["speed"] * delta
            lazer["object"].topleft = (round(lazer["x"]), round(lazer["y"]))



    # update game level 1 -> 2, 2 -> 3, 3 -> BATTLE_STATION
    if len(enemies) <= 0 and current_stage == STAGE_1:
        current_stage = STAGE_2


    # Draw assets right here
    canvas.fill(SCREEN_COLOR)

    # Game Background
    i = 0
    while (i < tiles_scroll):
        canvas.blit(background, (0, (background.get_height() * i) - background.get_height() + scroll))
        i += 1
    scroll += scroll_speed # Scroll speed!

    # Reset the scroll
    if abs(scroll) >= background.get_height():
        scroll = 0




        # Player
    if player_data["alive"]:
        canvas.blit(player_data["surface"], player_box)
    elif player_data["exploding_state"]:
        frame = int(player_data["exploding_timer"])
        canvas.blit(explosion_surface_frames[frame], player_box)


    if player_data["alive"]:
        canvas.blit(player_surface, player_box)


        # Player Lazers
    for lazer in player_lazers:
        if lazer["active"] == True:
            current_frame = lazer["frame"]
            canvas.blit(lazer["surface"][current_frame], (lazer["x"], lazer["y"]))

            if lazer["y"] < 0:
                lazer["active"] = False
                continue

            # enemy hit!
            for enemy in enemies:
                if enemy["alive"] and lazer["object"].colliderect(enemy["object"]):
                    explode_sound.play()
                    enemy["alive"] = False
                    enemy["exploding_state"] = True
                    enemy["exploding_timer"] = 0.0
                    score += 1

                    # kill lazer
                    lazer["activate"] = False
                    lazer["x"] = -16
                    lazer["y"] = 16
                    lazer["object"].topleft = (lazer["x"], lazer["y"])
                    break
        # Enemies
    for enemy in enemies:
        if enemy["alive"]:
            # Draw them at x and y
            enemy["object"].x = enemy["x"]
            enemy["object"].y = enemy["y"]
            canvas.blit(enemy["surface"], enemy["object"])
        elif enemy["exploding_state"]:
            frame = int(enemy["exploding_timer"])
            canvas.blit(explosion_surface_frames[frame], enemy["object"])

        # Enemy Lazers on player
    for lazer in enemy_lazers:
        if lazer["active"] == True:
            current_frame = lazer["frame"]
            canvas.blit(lazer["surface"][current_frame], (lazer["x"], lazer["y"]))

            if lazer["y"] > HEIGHT: # If enemy lazer passes the bottom of the screen, deactivate it
                lazer["active"] = False
                continue

            if player_data["alive"] == True and lazer["object"].colliderect(player_box):
                player_data["alive"] = False # TODO refactor this to incorporate "Health points" instead
                player_data["exploding_state"] = True
                explode_sound.play()
                player_data["exploding_timer"] = 0.0

                lazer["activate"] = False
                lazer["x"] = -16
                lazer["y"] = 16
                lazer["object"].topleft = (lazer["x"], lazer["y"])

    # Render Canvas and all assets scaled onto the game window
    pygame.transform.scale(canvas, screen_window.get_size(), screen_window)



    pygame.display.flip()

pygame.quit()

