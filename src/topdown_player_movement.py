import pygame

# The following functions return a list of 5 numbers:
# (left, right, up, down, speed)
# The above tuple is simply (1, 0, 0, 0, 2) left key pressed detection is true, and apply a speed multiplier of 0.8, or if it was down with a multiplier of 0.5
# the tuple would look something like: (0,0,0,1,0.5)


def get_movement(
    controls=None,
    allow_x=True,
    allow_y=True,
    allow_diagonal=True
):
    """Return a normalized Vector 2D direction with basic arrow keys treated as
    the default controls. Can be swapped out for WASD or a D-pad if need be."""

    if controls is None:
        controls = (
            pygame.K_LEFT,
            pygame.K_RIGHT,
            pygame.K_UP,
            pygame.K_DOWN
        )

    left, right, up, down = controls
    keys = pygame.key.get_pressed()

    direction = pygame.Vector2(
        (keys[right] - keys[left] if allow_x else 0),
        (keys[down] - keys[up] if allow_y else 0)
    )

    # If called for, disable diagnol movement
    if not allow_diagonal and direction.x != 0 and direction.y != 0:
        direction.y = 0

    # Prevent double diagnol movement momentuem
    if direction.length_squared() > 0:
        direction = direction.normalize()

    return direction