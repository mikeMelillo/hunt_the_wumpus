from __future__ import annotations
import random
from enum import Enum

cave = [[1, 4, 7], [0, 2, 9], [1, 3, 11], [2, 4, 13], [0, 3, 5], [4, 6, 14],
      [5, 7, 16], [0, 6, 8], [7, 9, 17], [1, 8, 10], [9, 11, 18], [2, 10, 12],
      [11, 13, 19], [3, 12, 14], [5, 13, 15], [14, 16, 19], [5, 15, 17],
      [8, 16, 18], [10, 17, 19], [12, 15, 18]]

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
    if assign_special_name() and len(special_room_names) > 0:
      self.name = special_room_names.pop()
    else:
      self.name = default_room_name

  def is_adjacent(self, other_room):
    return other_room.index in self.adjacent_rooms
  
  def __repr__(self):
    return f"{self.name} ({self.index})"