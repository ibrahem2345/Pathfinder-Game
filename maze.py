# import pygame
# from random import randrange, shuffle
#
# # Define the dimensions of the maze
# ROWS, COLS = 15, 20  # Smaller maze with 15 rows and 20 columns
# GRID_SIZE = 40  # Larger grid size for better visibility
# MAZE_LAYOUT = [[1 for _ in range(COLS)] for _ in range(ROWS)]
#
# def carve_maze(x, y):
#     directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
#     shuffle(directions)
#     for dx, dy in directions:
#         nx, ny = x + 2*dx, y + 2*dy
#         if 0 <= nx < COLS and 0 <= ny < ROWS and MAZE_LAYOUT[ny][nx] == 1:
#             MAZE_LAYOUT[ny][nx] = 0
#             MAZE_LAYOUT[y + dy][x + dx] = 0
#             carve_maze(nx, ny)
#
# # Carve the maze starting from the top-left corner
# MAZE_LAYOUT[1][1] = 0
# carve_maze(1, 1)
#
# # Ensure the edges of the maze are walls
# for i in range(ROWS):
#     MAZE_LAYOUT[i][0] = 1
#     MAZE_LAYOUT[i][COLS-1] = 1
# for j in range(COLS):
#     MAZE_LAYOUT[0][j] = 1
#     MAZE_LAYOUT[ROWS-1][j] = 1
#
# def draw_maze(game_display, maze_layout, grid_size):
#     for y, row in enumerate(maze_layout):
#         for x, cell in enumerate(row):
#             if cell == 1:
#                 pygame.draw.rect(game_display, (255, 255, 255), (x * grid_size, y * grid_size, grid_size, grid_size))
#             else:
#                 pygame.draw.rect(game_display, (0, 0, 0), (x * grid_size, y * grid_size, grid_size, grid_size))
#
# def initialize_game():
#     width, height = COLS * GRID_SIZE, ROWS * GRID_SIZE
#
#     game_display = pygame.display.set_mode((width, height))
#     pygame.display.set_caption("GREEDY GAME")
#
#     zombies = [pygame.image.load(f'z{i+1}.png') for i in range(4)]
#     character = pygame.image.load('z1.png')
#     grass_bg = pygame.image.load('grass.png')
#
#     character_speed = 4
#     zombie_speed = 1  # Slower speed for zombies
#
#     # Resize character to be bigger
#     character = pygame.transform.scale(character, (GRID_SIZE, GRID_SIZE))
#
#     # Resize zombies to be smaller
#     zombies = [pygame.transform.scale(zombie, (GRID_SIZE // 2, GRID_SIZE // 2)) for zombie in zombies]
#
#     width_of_character = character.get_width()
#     height_of_character = character.get_height()
#     width_of_zombie = zombies[0].get_width()
#     height_of_zombie = zombies[0].get_height()
#
#     # Ensure character spawns inside the maze
#     while True:
#         x, y = randrange(width), randrange(height)
#         if MAZE_LAYOUT[int(y // GRID_SIZE)][int(x // GRID_SIZE)] == 0:
#             break
#
#     # Ensure zombies spawn inside the maze
#     zombie_positions = []
#     for i in range(len(zombies)):
#         while True:
#             zx, zy = randrange(width), randrange(height)
#             if MAZE_LAYOUT[int(zy // GRID_SIZE)][int(zx // GRID_SIZE)] == 0:
#                 zombie_positions.append({'x': zx, 'y': zy, 'image': zombies[i % len(zombies)], 'path': [], 'target': None, 'stuck_count': 0})
#                 break
#
#     return width, height, GRID_SIZE, character_speed, zombie_speed, game_display, character, zombies, grass_bg, width_of_character, height_of_character, width_of_zombie, height_of_zombie, zombie_positions, x, y
