import pygame
import Classes.grid as gr
import Classes.citizen as cit
import logic

# pygame and screen setup

pygame.init()

pygame.mouse.set_cursor(pygame.cursors.arrow)

actual_size = (1000, 800) # Grid size in pixels
grid_size = (20, 20) # Grid cols and rows

screen_size = actual_size # FOR NOW, need to work in more display area for buttons etc

screen = pygame.display.set_mode(screen_size)

grid = gr.draw_grid()

cits = []

clock = pygame.time.Clock()


# Run game

running = True
game_start = False

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    if pygame.time.get_ticks() in range(15000, 18000):
                print("Game Start!")
                game_start = True

    if game_start == False:
        if pygame.mouse.get_pressed(3)[0]: # At start of game, allow player to select citizens
            clock.tick(5)
            x_clicked, y_clicked = pygame.mouse.get_pos()
            grid_x_clicked = int(x_clicked/grid.cell_width)
            grid_y_clicked = int(y_clicked/grid.cell_height)
            clicked_cell = grid.grid[grid_x_clicked][grid_y_clicked]
            if(clicked_cell.type != 'Citizen'): # Prevents duplicates!
                grid.grid[grid_x_clicked][grid_y_clicked] = cit.set_citizen(clicked_cell)
                cits.append(grid.grid[grid_x_clicked][grid_y_clicked])

    if game_start == True:
            
            clock.tick(1) # Slow down the game to 1 tick per second, so we can see the changes
            survived_cits = logic.does_it_die(grid, cits)
            new_cits = logic.does_it_spawn(grid) # Tried and tested independently of survived_cits, works
            cits = survived_cits + new_cits
            for item in cits:
                 print(item.row, item.col)
            grid = gr.draw_grid(cits)

    
    # draw the grid
    for row in grid.grid:
        for cell in row:
            pygame.draw.rect(screen, cell.colour, cell.rect) 


    # flip() the display to put your work on screen
    pygame.display.flip()





