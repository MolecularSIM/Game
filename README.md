
# Game
The Molecular SIM Game

Welcome to our simulation project, inspired by Conway's Game of Life. Our goal is to put a twist on the programmer's classic starter project, by taking the fundamental rules of Conway's Game of Life, and expanding it into a bigger world, adding new possibilities and constraints, to create limitless simulations.

The idea here, as it is more conceptual than finite, was to create modular building blocks, such that new rules and classes can be added to the simulation with ease, as new ideas arise.

**ALPHA VERSION : ** Play v0.1 now! [Click here](https://github.com/MolecularSIM/Game/releases/download/v0.1-alpha/Game-Alpha-0-1.zip) to install the .zip. Export, then run game_no_calc.exe to play.
**Step 1 - Create a fully functioning Game of Life clone**

The first step was to build a fully functioning Game of Life, with all of Conway's original rules included. To make this a modular, expandable project, we decided to use a Python class to define a cell within the game grid, such that any type of object within the game would be a subclass of it. 

Thus, the first instance of the game was build using Grid and Cell classes, with the Citizen subclass of Cell representing the individual "Citizens" in the simulation. Each citizen must abide by a specific set of rules, as do empty cells. See these rules (entirely identical to Conway's original game):

Citizens:
1. Each Citizen with one or no neighbors dies, as if by solitude.

2. Each Citizen with four or more neighbors dies, as if by overpopulation.

3. Each Citizen with two or three neighbors survives.

Empty Cells:
1. Each cell with three neighbors becomes populated.

Here is an example of the game, with these rules:

https://github.com/user-attachments/assets/e6b074f6-bf36-4a3c-a60f-5d1626f8c12d

# ToDo:

[In Progress - Need "Clear Screen" button] Improve GUI and player capability - allow pause/play function, smoother program termination, clear screen etc.

[X] Fix logic to match the cross setup on game of life - **Done - more testing to be sure**

[] Add food class, new rules for citizens based on food

[] Decide on direction for additions - Aim for random generation? Or entirely user-controlled?
