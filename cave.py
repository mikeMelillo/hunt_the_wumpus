from __future__ import annotations
import random
from enum import Enum


class RoomType(Enum):
  DINGY_CAVERN = 0
  RUBY_SPIRE = 1
  HALL_OF_MIRRORS = 2
  EMERALD_PALACE = 3
  AZURE_TEMPLE = 4

special_room_names = [
  "Palace of Wonders",
  "Ruby Spire",
  "Emerald Temple",
  "Coal Mine"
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
    self.special = None
    if assign_special_name() and len(special_room_names) > 0:
      self.name = special_room_names.pop()
    else:
      self.name = default_room_name

  def is_adjacent(self, other_room):
    return other_room.index in self.adjacent_rooms
  
  def __repr__(self):
    return f"{self.name} ({self.index})"