import pygame
import Classes.grid as gr
import Classes.citizen as cit
import logic
import pygame_widgets
from pygame_widgets.button import Button

# pygame and screen setup

pygame.init()

pygame.mouse.set_cursor(pygame.cursors.arrow)

actual_size = (600, 600) # Grid size in pixels
grid_size = (20, 20) # Grid cols and rows

screen_size = (actual_size[0], int(actual_size[1]+200)) # FOR NOW, need to work in more display area for buttons etc

screen = pygame.display.set_mode(screen_size)

grid = gr.draw_grid(actual_size, grid_size)

cits = []

clock = pygame.time.Clock()

GAME_START = pygame.event.custom_type()
GAME_PAUSE = pygame.event.custom_type()
UPDATE_GRID = pygame.event.custom_type()
CLEAR_GRID = pygame.event.custom_type()

def start_game():
     pygame.event.post(pygame.event.Event(GAME_START))
def pause_game():
     pygame.event.post(pygame.event.Event(GAME_PAUSE))
def quit_game():
     pygame.event.post(pygame.event.Event(pygame.QUIT))
def clear_grid():
     pygame.event.post(pygame.event.Event(CLEAR_GRID))


# Buttons

start_button = Button(
            screen,
            (actual_size[0]/2)-150,  # X-coordinate of top left corner
            actual_size[1],  # Y-coordinate of top left corner
            300,  # Width
            150,  # Height

            # Optional Parameters
            text='Start game', 
            fontSize=50,
            margin=20,  # Minimum distance between text/image and edge of button
            inactiveColour=(0, 255, 0),
            hoverColour=(100, 255, 100),
            pressedColour=(0, 255, 0),
            radius=20,  # Radius of border corners (leave empty for not curved)
            onClick=lambda: start_game()
)

exit_button = Button(
            screen,
            screen_size[0]-50,  # X-coordinate of top left corner
            screen_size[1]-50,  # Y-coordinate of top left corner
            40,  # Width
            40,  # Height

            # Optional Parameters
            text='X', 
            fontSize=15,
            margin=5,  # Minimum distance between text/image and edge of button
            inactiveColour=(255, 0, 0), 
            hoverColour=(255, 100, 0),
            pressedColour=(255, 0, 0),
            radius=0,  # Radius of border corners (leave empty for not curved)
            onClick=lambda: quit_game()
)

pause_button = Button(
            screen,
            (actual_size[0]/2)+150,  # X-coordinate of top left corner
            actual_size[1],  # Y-coordinate of top left corner
            100,  # Width
            50,  # Height

            # Optional Parameters
            text='Pause',
            fontSize=20,
            margin=5,  # Minimum distance between text/image and edge of button
            inactiveColour=(255, 234, 0),
            hoverColour=(255, 191, 0),
            pressedColour=(255, 234, 0),
            radius=20,  # Radius of border corners (leave empty for not curved)
            onClick=lambda: pause_game()
)

clear_button = Button(
            screen,
            0,  # X-coordinate of top left corner
            actual_size[1],  # Y-coordinate of top left corner
            150,  # Width
            100,  # Height

            # Optional Parameters
            text='Clear Grid',
            fontSize=20,
            margin=5,  # Minimum distance between text/image and edge of button
            inactiveColour=(255, 234, 0),
            hoverColour=(255, 191, 0),
            pressedColour=(255, 234, 0),
            radius=20,  # Radius of border corners (leave empty for not curved)
            onClick=lambda: clear_grid()
)

# Run game

running = True
game_started = False
is_update_frame = False

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.time.set_timer(UPDATE_GRID, 0)
        if event.type == GAME_START:
            game_started = True
            pygame.time.set_timer(UPDATE_GRID, 1000)
        if event.type == GAME_PAUSE:
            if game_started == False:
                game_started = True
                pygame.time.set_timer(UPDATE_GRID, 1000)
            else:
                game_started = False
                pygame.time.set_timer(UPDATE_GRID, 0)
        if event.type == UPDATE_GRID:
            is_update_frame = True
        if event.type == CLEAR_GRID:
            if game_started == False:
                grid = gr.draw_grid(actual_size, grid_size)
                cits = []
    if game_started == True:

        # is_update_frame ensures that the grid is only updated once every second, but keeps the tick rate fast for button clicks etc
        if is_update_frame:
            survived_cits = logic.does_it_die(grid, cits)
            new_cits = logic.does_it_spawn(grid) # Tried and tested independently of survived_cits, works
            cits = survived_cits + new_cits
            grid = gr.draw_grid(actual_size, grid_size, cits)
            is_update_frame = False
            # Logic for game over

            if not len(cits):
                    print("Game over, society has collapsed!")
                    game_started = False

    # draw the grid
    
    for row in grid.grid:
        for cell in row:
            pygame.draw.rect(screen, cell.colour, cell.rect) 
            pygame.draw.rect(screen, pygame.Color(128,128,128), cell.rect, 1)
    
    if game_started == False:
            
            if pygame.mouse.get_pressed(3)[0]: # At start of game, allow player to select citizens
                clock.tick(5)
                x_clicked, y_clicked = pygame.mouse.get_pos()
                if x_clicked <= actual_size[0] and y_clicked <= actual_size[1]:
                    col_clicked = int(x_clicked/grid.cell_width)
                    row_clicked = int(y_clicked/grid.cell_height)
                    clicked_cell = grid.grid[row_clicked][col_clicked]
                    clicked = False
                    if(clicked_cell.type != 'Citizen'): # Prevents duplicates!
                        grid.grid[row_clicked][col_clicked] = cit.set_citizen(clicked_cell)
                        cits.append(grid.grid[row_clicked][col_clicked])
                        clicked = True
                    # Below to delete citizens, but it makes the game require a double click for some reason
                    """
                    if(clicked == False and clicked_cell.type == 'Citizen'):
                        grid.grid[row_clicked][col_clicked] = cit.kill_citizen(clicked_cell)
                        cits.remove(clicked_cell)
                    """
                        
    # update widgets and flip display
    
    pygame_widgets.update(pygame.event.get())  # Call once every loop to allow widgets to render and listen
    pygame.display.update()
    pygame.display.flip()