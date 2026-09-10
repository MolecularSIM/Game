import pygame
import Classes.grid as gr
import Classes.citizen as cit
import logic

# pygame setup
pygame.init()

screen_size = (800, 600) # To edit window size and grid size

screen = pygame.display.set_mode(screen_size)

clock = pygame.time.Clock()

# Below is an example grid with 3 citizens. I've tested the num_neighbours function on this, and it works
"""
grid = gr.Grid(screen_size[0], screen_size[1], 10, 10) # Test grid
grid.grid[2][2].colour = (255, 0, 0)  # Test colour
grid.grid[3][3].colour = (255, 0, 0)  # Test colour
grid.grid[2][2].type = "Citizen"
grid.grid[3][3].type = "Citizen"
grid.grid[1][1].type = "Citizen"
grid.grid[1][1].colour = (255, 0, 0)

print(logic.num_neighbours(grid, grid.grid[2][2]))
"""

running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # draw the grid
    for row in grid.grid:
        for cell in row:
            pygame.draw.rect(screen, cell.colour, cell.rect)  # black grid lines

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60



