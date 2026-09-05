import pygame
import Classes.citizen_class as cit
from pygame_gridcalculator import GridCalculator

cit1 = cit.Citizen(age=1, position=(2, 2))
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
grid = GridCalculator(screen.get_width(), screen.get_height(), 4, 4)
clock = pygame.time.Clock()
running = True
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    grid.draw_grid_to_surface(screen, (255, 255, 255))  # white background with black grid lines

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()