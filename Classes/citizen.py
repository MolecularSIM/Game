
import Classes.grid as gr # This doesn't make sense but game_no_calc won't run without Classes.grid here, even though it's already in Classes. Worth putting full project directory here

class Citizen(gr.Cell):
    def __init__(self, grid, row, col, width, height, colour=(255,191,0), type="Citizen"):
        self.row = row
        self.col = col
        self.width = width
        self.height = height
        self.colour = colour
        self.grid = grid

        super().__init__(grid, row, col, width, height, colour, type)

    def num_neighbours(self, grid, row, col, range=1):
        
        # Input is range (1 by default), returns [number of neighbouring citizens, list of neighbouring citizen objects]
        
        x_range = [row-range, row, row+range]
        y_range = [col-range, col, col+range]
        neighbours_pos = []
        num_neighbours = 0
        
        for x in x_range:
            for y in y_range:
                neighbour = grid[x][y]
                if neighbour.type == "Citizen" and neighbour != self:
                    neighbours_pos.append([neighbour.row, neighbour.col])
                    num_neighbours += 1
        return [num_neighbours, neighbours_pos]
    
def set_citizen(cell):
    citizen = Citizen(cell.grid, cell.row, cell.col, cell.width, cell.height)
    return citizen

    

