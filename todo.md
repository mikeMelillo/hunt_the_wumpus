- Write tests for each class
- Reorg code to src/ and /tests
- Refactor classes to un-nest some callback hell
- Fire arrow should lose charge after a miss
- Catch index out of range for invalid user input on move choice
- Wumpus can move into player's room


# DONE
- *Emerald Temple:* Cover pit with emerald path?
- If you run out of ammo killing the wumpus, you should win, not lose
- Bats and pits shouldn't get positioned into special rooms
- The player should never start in a special room
- *Palace of Wonders:* Will reveal the current location of the Wumpus
- *Ruby Spire:* Provides a firey boon to your shots, a hit will deal 2 damage when shot from the spire!
- wumpus isn't always moving to a new room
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