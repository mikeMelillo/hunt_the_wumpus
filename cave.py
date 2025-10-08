from __future__ import annotations
import random
import utils

special_room_names = [
  "Palace of Wonders",
  "Ruby Spire",
  "Emerald Temple",
]

default_room_name = "Dark, Dingy Cavern"

def assign_special_name():
  rand_val = random.random()
  return rand_val > 0.5

class Room: 
  def __init__(self, index: int, neighbors: list[int]):
    self.index = index
    self.adjacent_rooms = neighbors
    self.charged = False
    if assign_special_name() and len(special_room_names) > 0:
      self.name = special_room_names.pop()
      self.charged = True
    else:
      self.name = default_room_name

  def is_adjacent(self, other_room):
    return other_room.index in self.adjacent_rooms
  
  def __repr__(self):
    return f"{self.name} ({self.index})"
  
  def call_special(self, player, wumpus):
    if self.name == None:
      utils.print_style(f"{self} has no special properties", "FAILURE")
      return None
    if not self.charged:
      utils.print_style(f"{self} is no longer charged...", "FAILURE")
      return None
    match self.name:
      case "Palace of Wonders":
        utils.print_style(f"The wumpus is currently in {wumpus.position}", "INTERACTION")
        pass
      case "Ruby Spire":
        utils.print_style(f"You next arrow is dipped in flame, strike the beast!", "INTERACTION")
        player.fire_arrow = True
        pass
      case "Emerald Temple":
        utils.print_style(f"Look dawg I ain't figured this one out yet", "INTERACTION")
        pass
    
    self.charged = False
    return None