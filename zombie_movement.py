from random import choice
import pygame

def collision_has_occurred(zombie, x, y, width_of_character, height_of_character, width_of_zombie, height_of_zombie):
    zombie_rect = pygame.Rect(zombie['x'], zombie['y'], width_of_zombie, height_of_zombie)
    character_rect = pygame.Rect(x, y, width_of_character, height_of_character)
    return zombie_rect.colliderect(character_rect)

def update_zombies(zombie_positions, char_pos, frame_count, search_algorithm, game_display, collision_has_occurred, width, height, GRID_SIZE, zombie_speed, width_of_zombie, height_of_zombie, width_of_character, height_of_character, x, y, obstacles):
    for zombie in zombie_positions:
        z_pos = (int(zombie['x'] // GRID_SIZE), int(zombie['y'] // GRID_SIZE))

        # Recalculate path less frequently to reduce lag
        if frame_count % 30 == 0 or not zombie['path'] or zombie['stuck_count'] > 15:
            zombie['path'] = search_algorithm(z_pos, char_pos, width, height, GRID_SIZE, obstacles)
            if zombie['path']:
                zombie['target'] = zombie['path'][0]
            zombie['stuck_count'] = 0

        if zombie['path'] and zombie['target']:
            target_x, target_y = zombie['target'][0] * GRID_SIZE, zombie['target'][1] * GRID_SIZE
            prev_x, prev_y = zombie['x'], zombie['y']

            dx = zombie_speed if zombie['x'] < target_x else -zombie_speed if zombie['x'] > target_x else 0
            dy = zombie_speed if zombie['y'] < target_y else -zombie_speed if zombie['y'] > target_y else 0

            next_x = zombie['x'] + dx
            next_y = zombie['y'] + dy

            next_x = max(0, min(next_x, width - width_of_zombie))
            next_y = max(0, min(next_y, height - height_of_zombie))

            zombie_rect = pygame.Rect(next_x, next_y, width_of_zombie, height_of_zombie)

            if not any(obstacle.colliderect(zombie_rect) for obstacle in obstacles):
                zombie['x'] = next_x
                zombie['y'] = next_y
            else:
                # Try to move around the obstacle in a smoother manner
                move_directions = [
                    (dx, dy - zombie_speed),  # Up
                    (dx, dy + zombie_speed),  # Down
                    (dx + zombie_speed, dy),  # Right
                    (dx - zombie_speed, dy)   # Left
                ]
                path_found = False
                for move_dx, move_dy in move_directions:
                    alt_x = zombie['x'] + move_dx
                    alt_y = zombie['y'] + move_dy
                    alt_x = max(0, min(alt_x, width - width_of_zombie))
                    alt_y = max(0, min(alt_y, height - height_of_zombie))
                    alt_rect = pygame.Rect(alt_x, alt_y, width_of_zombie, height_of_zombie)
                    if not any(obstacle.colliderect(alt_rect) for obstacle in obstacles):
                        zombie['x'] = alt_x
                        zombie['y'] = alt_y
                        path_found = True
                        break
                if not path_found:
                    zombie['stuck_count'] += 1
                    if zombie['stuck_count'] > 5:
                        zombie['path'] = search_algorithm(z_pos, char_pos, width, height, GRID_SIZE, obstacles)
                        if zombie['path']:
                            zombie['target'] = zombie['path'][0]
                        zombie['stuck_count'] = 0

            if (int(zombie['x'] // GRID_SIZE), int(zombie['y'] // GRID_SIZE)) == zombie['target']:
                if zombie['path']:
                    zombie['path'].pop(0)
                zombie['target'] = zombie['path'][0] if zombie['path'] else None

        game_display.blit(zombie['image'], (zombie['x'], zombie['y']))

        if collision_has_occurred(zombie, x, y, width_of_character, height_of_character, width_of_zombie, height_of_zombie):
            return True  # Indicate game over

    return False
