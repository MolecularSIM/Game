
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

    
    
def set_citizen(cell):
    citizen = Citizen(cell.grid, cell.row, cell.col, cell.width, cell.height)
    return citizen

def kill_citizen(citizen):
    fresh_cell = gr.Cell(citizen.grid, citizen.row, citizen.col, citizen.width, citizen.height)
    return fresh_cell

    

