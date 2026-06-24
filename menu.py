import pygame

def draw_text(surface, text, size, x, y):
    pygame.font.init()  # Initialize the font module
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, (255, 255, 255))
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surface.blit(text_surface, text_rect)

def show_game_over_screen(game_display, width, height):
    game_display.fill((0, 0, 0))
    draw_text(game_display, "Game Over", 64, width // 2, height // 3)
    draw_text(game_display, "Press R to Restart", 32, width // 2, height // 2)
    pygame.display.update()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    waiting = False
                    from main import main  # Import main function to restart the game
                    main()

def start_menu(game_display):
    pygame.init()  # Initialize Pygame
    menu = True
    while menu:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    menu = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    quit()

        game_display.fill((0, 0, 0))
        draw_text(game_display, "Chaising Game", 64, game_display.get_width() // 2, game_display.get_height() // 4)
        draw_text(game_display, "Press ENTER to Start", 32, game_display.get_width() // 2, game_display.get_height() // 2)
        draw_text(game_display, "Press Q to Quit", 32, game_display.get_width() // 2, game_display.get_height() // 1.5)

        pygame.display.update()
