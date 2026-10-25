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

    survived_citizens = citizens

    for cit in citizens:
        neighbours = grid.Cell.num_neighbours(cit, gr, cit.row, cit.col)
        
        if(neighbours[0] <= 1 or neighbours[0] >= 4):
            survived_citizens.remove(cit)
    
    return survived_citizens
            


def does_it_spawn(gr, citizens):
    birth_positions = []

    # Check the current grid without changing it.
    for row in range(gr.rows):
        for col in range(gr.cols):
            cell = gr.grid[row][col]

            if cell.type != "Citizen":
                neighbour_count = grid.Cell.num_neighbours(
                    cell, gr, row, col
                )[0]

                if neighbour_count == 3:
                    birth_positions.append((row, col))

    # Apply births only after all neighbour counts have been checked.
    # for row, col in birth_positions:
    #     new_citizen = citizen.set_citizen(gr.grid[row][col])
    #     gr.grid[row][col] = new_citizen
    #     citizens.append(new_citizen)
    #     print(f"Spawning citizen at row: {row}, col: {col}")

    return birth_positions  # Return the positions where citizens should spawn

"""
gr = grid.Grid(500, 500, 10, 10)
gr.grid[9][9] = citizen.set_citizen(gr.grid[9][9])
print(gr.grid[9][9].type)
does_it_spawn(gr)
"""





