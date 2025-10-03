from __future__ import annotations
from cave import Room
from entity import Entity
import random
import math

class Wumpus(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
    self.is_alive = True
    self.health = 3
  
  def eat_player(self, player:Entity):
    player.is_alive = False
    print(f"Oh no, the Wumpus got you!")

  def hit(self, player_index: int, available_rooms: list[Room]):
    self.health -= 1
    print(f"You hit the wumpus! He has {self.health} remaining health.")
    if self.health <= 0:
      self.is_alive = False
    else:     
      print("The Wumpus retreats to another room...")
      adjacent_rooms = self.position.adjacent_rooms.copy()
      adjacent_rooms.remove(player_index)
      new_room_index = adjacent_rooms[ math.floor(random.random() * len(adjacent_rooms)) ]
      for room in available_rooms:
        if room.index == new_room_index:
          self.move(room)
      
  def missed(self, available_rooms: list[Room]):
    roll_move = random.random() > 0.25
    if roll_move:
      print("The Wumpus stirred!")
      print(f"Wumpus will choose from available rooms: {available_rooms}")
      adjacent_rooms = self.position.adjacent_rooms
      print(f".. and adjacent rooms: {adjacent_rooms}")
      new_room_index = adjacent_rooms[ math.floor(random.random() * len(adjacent_rooms)) ]
      for room in available_rooms:
        if room.index == new_room_index:
          self.move(room)
      print("He moved to a new room...")
    else:
      print("The Wumpus continues to snore...")