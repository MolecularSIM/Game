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

    def num_neighbours(self, grid, row, col, depth=1):
            
            # Input is range (1 by default), returns [number of neighbouring citizens, list of neighbouring citizen objects]
            
            x_range = []
            for item in range(row-depth, row+depth+1):
                if item < grid.rows and item >= 0:
                    x_range.append(item)
                    
            y_range = []
            for item in range(col-depth, col+depth+1):
                if item < grid.cols and item >= 0:
                    y_range.append(item)
            neighbours_pos = []
            num_neighbours = 0
            
            for x in x_range:
                for y in y_range:
                    neighbour = grid.grid[x][y]
                    if neighbour.type == "Citizen" and neighbour != self:
                        neighbours_pos.append([neighbour.row, neighbour.col])
                        num_neighbours += 1
            return [num_neighbours, neighbours_pos]
# Note for Josh
# Defined simple grid and cell classes, which can easily draw rect objects to the screen in game_no_calc
# (kept game.py as is for now, but happy to remove it at this point if you want)


def draw_grid(citizens=None):

    actual_size = (1000, 800) # Grid size in pixels
    grid_size = (20, 20) # Grid cols and rows

    screen_size = actual_size # FOR NOW, need to work in more display area for buttons etc

    grid = Grid(actual_size[0], actual_size[1], grid_size[0], grid_size[1])

    if citizens != None:
        for cit in citizens:
            grid.grid[cit.row][cit.col] = cit

    return grid









