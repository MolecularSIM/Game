
# Here lies the logic for the game. This should contain functions to check the status of citizens on the grid according to the ruleset
# Josh - We can add to this ruleset as we go, but I've put starting points in here


"""

Ruleset

Conway's rules

1. Each cell with one or no neighbours dies, as if by solitude.

2. Each cell with four or more neighbours dies, as if by overpopulation

3. Each cell with two or three neighbours survives.

4. Unpopulated space with three neighbours becomes populated.

"""


def num_neighbours(grid, citizen, range=1):

    # Input is a citizen object, should return a list of any neighbouring citizens (range to be added later)

    x_range = [citizen.row-range, citizen.row, citizen.row+range]
    y_range = [citizen.col-range, citizen.col, citizen.col+range]
    neighbours = []
    num_neighbours = 0

    for x in x_range:
        for y in y_range:
            neighbour = grid.grid[x][y]
            if neighbour.type == "Citizen" and neighbour != citizen:
                neighbours.append(neighbour)
                num_neighbours += 1
    return num_neighbours, neighbours

