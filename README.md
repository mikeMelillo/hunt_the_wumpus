# Hunt the Wumpus

Modest implementation of hunt the wumpus built to run in the python shell.

Run with `uv run main.py` because I haven't learned how to package these as distributable packages yet. Maybe next time.

Run with --debug to see test output

## Rules of the Game

### Basics

- Game consists of a 20 room labyrinth, which is a collapsed dodecahedron
- Each room is connected to 3 other adjacent rooms
- The player must find and kill the Wumpus
- The player has 5 arrows to kill the Wumpus

### Winning & Losing

- If the player dies in the cave from one of the hazards (described below) or runs out of arrows, the player loses
- If the player kills the wumpus, the player wins

### Hazards

**Wumpus 🐻**

- If the player enters a room with the Wumpus, the Wumpus eats the player

**Giant Bats 🦇**

- If the player enters a room with a bat, the player is transported to a random empty room

**Bottomless Pits 🕳**

- If the player enters a room with the bottomless pit, the player falls in and loses

**Special Rooms**

- Unlike the original game, this version of HTW has unique rooms that affect the flow of the game.
- Choose your timing wisely, you can only use each tower once per game!
- *Palace of Wonders:* Will reveal the current location of the Wumpus
- *Ruby Spire:* Provides a firey boon to your shots, a hit will deal 2 damage when shot from the spire!
- *Emerald Temple:* Covers up the pits and allows you to walk over them

### Turns

Each turn the player can either walk into an adjacent room or shoot into an adjacent room.

When the player enters a room, he "senses" what happens in adjacent rooms:

- Nearby Wumpus: "You smell something terrible nearby."
- Nearby bat: "You hear a rustling."
- Nearby pit: "You feel a cold wind blowing from a nearby cavern."

When the player shoots, the player wins the game if he is shooting in the room with the Wumpus.
If the player shoots into another room, the Wumpus has a 75% of waking up and moving into an adjacent room. If this is the room with the player, he eats the player.