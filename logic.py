
# Here lies the logic for the game. This should contain functions to check the status of citizens on the grid according to the ruleset
# Josh - We can add to this ruleset as we go, but I've put starting points in here

import Classes.grid as grid
import Classes.citizen as citizen

"""

Ruleset

Conway's rules

1. Each cell with one or no neighbours dies, as if by solitude.

2. Each cell with four or more neighbours dies, as if by overpopulation

3. Each cell with two or three neighbours survives.

4. Unpopulated space with three neighbours becomes populated.


"""

# This space I've left for us to write the rule logic in. I've put 'num_neighbours' in the cell class

def does_it_die(gr, citizens):

    "Takes grid and array of citizens as argument, returns updated grid with dead citizens"

    for cit in citizens:
        neighbours = grid.Cell.num_neighbours(cit, gr, cit.row, cit.col)
        
        if(neighbours[0] <= 1 or neighbours[0] >= 4):
            gr.grid[cit.row][cit.col] = citizen.kill_citizen(cit)
            citizens.remove(cit)
    return [gr, citizens]
            


def does_it_spawn(gr, citizens):
    
    "Takes grid object, and decides whether a citizen spawns in any unoccupied spaces with at least one neighbour, also takes citizen array as arg to keep track"
    for row in range(0, gr.rows):
        for col in range(0, gr.cols):
            cell = gr.grid[row][col]
            if cell.type != "Citizen":
                cell_neighbours = grid.Cell.num_neighbours(cell, gr, row, col)[0]

                if cell_neighbours == 3:
                    gr.grid[row][col] = citizen.set_citizen(gr.grid[row][col])
                    citizens.append(gr.grid[row][col])
                    
    return [gr, citizens]

"""
gr = grid.Grid(500, 500, 10, 10)
gr.grid[9][9] = citizen.set_citizen(gr.grid[9][9])
print(gr.grid[9][9].type)
does_it_spawn(gr)
"""





