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
# This displays the number of neighbours and a list of their positions on the grid
"""
grid = gr.Grid(screen_size[0], screen_size[1], 10, 10) # Test grid
cits = []
for i in range(0,4):
    citizen = cit.Citizen(grid.grid, grid.grid[i][i].row, grid.grid[i][i].col, grid.grid[i][i].width, grid.grid[i][i].height)
    grid.grid[i][i] = citizen
    cits.append(citizen)

print(grid.grid[2][2].num_neighbours(grid.grid, cits[2].row, cits[2].col))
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



