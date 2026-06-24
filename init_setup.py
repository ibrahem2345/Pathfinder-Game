import pygame
from random import randrange

def is_valid_spawn_position(x, y, width_of_zombie, height_of_zombie, obstacles):
    """Check if the spawn position is valid (not inside any obstacle)."""
    zombie_rect = pygame.Rect(x, y, width_of_zombie, height_of_zombie)
    return not any(obstacle.colliderect(zombie_rect) for obstacle in obstacles)

def initialize_game():
    width, height = 1000, 800
    GRID_SIZE = 50

    pygame.init()  # Initialize Pygame
    game_display = pygame.display.set_mode((width, height))
    pygame.display.set_caption("A* GAME")

    zombies = [pygame.image.load(f'z{i+1}.png') for i in range(3)]
    character = pygame.image.load('guy.png')
    character_image_right = character  # Original image facing right
    character_image_left = pygame.transform.flip(character, True, False)  # Flip horizontally

    grass_bg = pygame.image.load('grass.png')

    character_speed = 6
    zombie_speed = 1

    width_of_character = character.get_width()
    height_of_character = character.get_height()
    width_of_zombie = zombies[0].get_width()
    height_of_zombie = zombies[0].get_height()

    x, y = (width * 0.9), (height * 0.5)  # Initial position for the character

    obstacles = [
        pygame.Rect(200, 150, 100, 50),
        pygame.Rect(600, 450, 100, 50)
    ]

    zombie_positions = []
    for i in range(len(zombies)):  # Adjust the number of zombies as needed
        while True:
            zx, zy = randrange(width), randrange(height)
            if is_valid_spawn_position(zx, zy, width_of_zombie, height_of_zombie, obstacles):
                zombie_positions.append({'x': zx, 'y': zy, 'image': zombies[i % len(zombies)], 'path': [], 'target': None, 'stuck_count': 0})
                break

    return width, height, GRID_SIZE, character_speed, zombie_speed, game_display, character, zombies, grass_bg, width_of_character, height_of_character, width_of_zombie, height_of_zombie, zombie_positions, x, y, obstacles
