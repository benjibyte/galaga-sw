# This is a plugin file I made for collisions in my pygame collection
import pygame

# Circle hitboxes for projectiles
def check_circle(projectile_x, projectile_y, projectile_radius, enemy_x, enemy_y, enemy_radius) -> bool:
    distance_x = projectile_x - enemy_x
    distance_y = projectile_y - enemy_y
    radius_sum = projectile_radius + enemy_radius
    return (distance_x ** 2 + distance_y ** 2) <= radius_sum ** 2

