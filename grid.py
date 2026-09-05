import pygame

def Grid(width, height, rows, cols):
    grid = []
    cell_width = width // cols
    cell_height = height // rows
    for row in range(rows):
        grid_row = []
        for col in range(cols):
            rect = pygame.Rect(col * cell_width, row * cell_height, cell_width, cell_height)
            grid_row.append(0)
        grid.append(grid_row)
    return grid

grid = Grid(1280, 720, 4, 4)
print(grid)


