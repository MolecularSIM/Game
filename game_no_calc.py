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

def start_game():
     pygame.event.post(pygame.event.Event(GAME_START))
def pause_game():
     pygame.event.post(pygame.event.Event(GAME_PAUSE))

# Start button from pygame widgets

start_button = Button(
# Mandatory Parameters
screen,  # Surface to place button on
(actual_size[0]/2)-150,  # X-coordinate of top left corner
actual_size[1],  # Y-coordinate of top left corner
300,  # Width
150,  # Height

# Optional Parameters
text='Start game',  # Text to display
fontSize=50,  # Size of font
margin=20,  # Minimum distance between text/image and edge of button
inactiveColour=(255, 234, 0),  # Colour of button when not being interacted with
hoverColour=(255, 191, 0),  # Colour of button when being hovered over
pressedColour=(255, 234, 0),  # Colour of button when being clicked
radius=20,  # Radius of border corners (leave empty for not curved)
onClick=lambda: start_game()  # Function to call when clicked on
)

# Exit Button

exit_button = Button(
# Mandatory Parameters
screen,  # Surface to place button on
screen_size[0]-50,  # X-coordinate of top left corner
screen_size[1]-50,  # Y-coordinate of top left corner
40,  # Width
40,  # Height

# Optional Parameters
text='X',  # Text to display
fontSize=15,  # Size of font
margin=5,  # Minimum distance between text/image and edge of button
inactiveColour=(255, 0, 0),  # Colour of button when not being interacted with
hoverColour=(255, 100, 0),  # Colour of button when being hovered over
pressedColour=(255, 0, 0),  # Colour of button when being clicked
radius=0,  # Radius of border corners (leave empty for not curved)
onClick=lambda: pygame.event.post(pygame.event.Event(pygame.QUIT))  # Function to call when clicked on
)

# Run game

running = True
game_started = False

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == GAME_START:
            game_started = True
        if event.type == GAME_PAUSE:
            game_started = not(game_started)

    if game_started == True:
            
            clock.tick(1) # Slow down the game to 1 tick per second, so we can see the changes
            survived_cits = logic.does_it_die(grid, cits)
            new_cits = logic.does_it_spawn(grid) # Tried and tested independently of survived_cits, works
            cits = survived_cits + new_cits
            grid = gr.draw_grid(actual_size, grid_size, cits)

            # Logic for game over

            if not len(cits):
                 print("Game over, society has collapsed!")
                 game_started = False

            # Logic for pause/restart game

            pause_button = Button(
            # Mandatory Parameters
            screen,  # Surface to place button on
            (actual_size[0]/2)+150,  # X-coordinate of top left corner
            actual_size[1],  # Y-coordinate of top left corner
            100,  # Width
            50,  # Height

            # Optional Parameters
            text='Pause/Unpause',  # Text to display
            fontSize=10,  # Size of font
            margin=5,  # Minimum distance between text/image and edge of button
            inactiveColour=(255, 234, 0),  # Colour of button when not being interacted with
            hoverColour=(255, 191, 0),  # Colour of button when being hovered over
            pressedColour=(255, 234, 0),  # Colour of button when being clicked
            radius=20,  # Radius of border corners (leave empty for not curved)
            onClick=lambda: pause_game()  # Function to call when clicked on
            )
            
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
                    if(clicked_cell.type != 'Citizen'): # Prevents duplicates!
                        grid.grid[row_clicked][col_clicked] = cit.set_citizen(clicked_cell)
                        cits.append(grid.grid[row_clicked][col_clicked])
    
    # update widgets and flip display
    
    pygame_widgets.update(pygame.event.get())  # Call once every loop to allow widgets to render and listen
    pygame.display.update()
    pygame.display.flip()





