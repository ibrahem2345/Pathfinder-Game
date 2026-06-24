import math
import pygame
from init_setup import initialize_game
from menu import start_menu, show_game_over_screen
from pathfinding import a_star
from zombie_movement import update_zombies, collision_has_occurred


def main():
    global x, y, y_change, x_change, frame_count, dead, velocity, max_speed, acceleration, deceleration

    (width, height, GRID_SIZE, character_speed, zombie_speed, game_display, character, zombies, grass_bg,
     width_of_character, height_of_character, width_of_zombie, height_of_zombie, zombie_positions, x, y,
     obstacles) = initialize_game()

    y_change, x_change = 0, 0
    velocity = 0
    max_speed = character_speed
    acceleration = 0.5
    deceleration = 0.5

    start_menu(game_display)

    clock = pygame.time.Clock()

    frame_count = 0
    dead = False
    keys = {pygame.K_UP: False, pygame.K_DOWN: False, pygame.K_LEFT: False, pygame.K_RIGHT: False}

    while not dead:
        frame_count += 1
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                dead = True
            if event.type == pygame.KEYDOWN:
                if event.key in keys:
                    keys[event.key] = True
            if event.type == pygame.KEYUP:
                if event.key in keys:
                    keys[event.key] = False

        x_change = 0
        y_change = 0
        if keys[pygame.K_UP]:
            y_change -= 1
        if keys[pygame.K_DOWN]:
            y_change += 1
        if keys[pygame.K_LEFT]:
            x_change -= 1
        if keys[pygame.K_RIGHT]:
            x_change += 1

        # Apply acceleration and deceleration
        if x_change != 0 or y_change != 0:
            velocity = min(max_speed, velocity + acceleration)
        else:
            velocity = max(0, velocity - deceleration)

        if x_change != 0 and y_change != 0:
            x_change /= math.sqrt(2)
            y_change /= math.sqrt(2)

        next_x, next_y = x + x_change * velocity, y + y_change * velocity

        if 0 <= next_x < width - width_of_character and 0 <= next_y < height - height_of_character:
            if not any(obstacle.colliderect(pygame.Rect(next_x, next_y, width_of_character, height_of_character)) for
                       obstacle in obstacles):
                x, y = next_x, next_y

        game_display.blit(grass_bg, (0, 0))

        for obstacle in obstacles:
            pygame.draw.rect(game_display, (255, 0, 0), obstacle)

        game_display.blit(character, (x, y))

        char_pos = (int(x // GRID_SIZE), int(y // GRID_SIZE))
        if update_zombies(zombie_positions, char_pos, frame_count, a_star, game_display, collision_has_occurred, width,
                          height, GRID_SIZE, zombie_speed, width_of_zombie, height_of_zombie, width_of_character,
                          height_of_character, x, y, obstacles):
            show_game_over_screen(game_display, width, height)
            break

        pygame.display.update()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
