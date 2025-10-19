from __future__ import annotations
import random
import src.utils as utils

special_room_names = [
  "Palace of Wonders",
  "Ruby Spire",
  "Emerald Temple",
]

default_room_name = "Dark, Dingy Cavern"

def assign_special_name():
  rand_val = random.random()
  return rand_val > 0.75

class Room: 
  def __init__(self, index: int, neighbors: list[int], override_special: str = ""):
    self.index = index
    self.adjacent_rooms = neighbors
    self.charged = False
    if assign_special_name() and len(special_room_names) > 0:
      self.name = special_room_names.pop()
      self.charged = True
    elif override_special != "":
      self.name = override_special
      self.charged = True
    else:
      self.name = default_room_name

  def is_adjacent(self, other_room):
    return other_room.index in self.adjacent_rooms
  
  def __repr__(self):
    return f"{self.name} ({self.index})"
  
  def call_special(self, player, wumpus, pits):
    if self.name == None:
      utils.print_style(f"{self} has no special properties", "FAILURE")
      return None
    if not self.charged:
      utils.print_style(f"{self} is no longer charged...", "FAILURE")
      return None
    match self.name:
      case "Palace of Wonders":
        utils.print_style(f"The wumpus is currently in {wumpus.position}", "PALACE")
        pass
      case "Ruby Spire":
        utils.print_style(f"Your next arrow is dipped in flame, strike the beast!", "RUBY")
        player.fire_arrow = True
        pass
      case "Emerald Temple":
        utils.print_style(f"The pits have been covered over by emerald paths!", "EMERALD")
        for pit in pits:
          pit.cover()
        pass
    
    self.charged = False
    return None