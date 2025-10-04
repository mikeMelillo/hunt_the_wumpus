- what should special rooms do?
- wumpus isn't always moving to a new room

# DONE
- if player moves into the wumpus room, the next turn starts instead of immediately ending the game
- add coloring to output text
- wumpus is moving to an integer, not a room... available rooms needs to be in here
- wumpus kills player on entry
- wumpus should be smelly
- bats should rustle
- implement bats
- implement pits
- display player arrows at start of turn
- wumpus only moves if shot is in adjacent room

- add debug flag as an argv to main
- if player moves into the wumpus room, the next turn starts instead of immediately ending the game .. debug flag is now in a config module, main sets this with argv and then other modules import it as needed