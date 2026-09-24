import pygame

class Grid:
    def __init__(self, width, height, rows, cols):
        self.width = width
        self.height = height
        self.rows = rows
        self.cols = cols
        self.cell_width = width // cols
        self.cell_height = height // rows
        self.grid = [[Cell(self, row, col, self.cell_width, self.cell_height) for row in range(rows)] for col in range(cols)]

class Cell:

    # type argument could be used to classify a citizen, food etc. 
    # "empty" is default

    def __init__(self, grid, row, col, width, height, colour=(0,0,0), type="Empty"):
        self.row = row
        self.col = col
        self.width = width
        self.height = height
        self.colour = colour
        self.rect = pygame.Rect(col * width, row * height, width, height)
        self.type = type
        self.grid = grid

# Note for Josh
# Defined simple grid and cell classes, which can easily draw rect objects to the screen in game_no_calc
# (kept game.py as is for now, but happy to remove it at this point if you want)

def get_cell_from_pos(x, y, x_pixels, y_pixels, cols, rows):

    # From real display coords, calculate the row and column of the corresponding grid cell

    cell_le








