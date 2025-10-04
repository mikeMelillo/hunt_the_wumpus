from __future__ import annotations
import config
from entity import Entity
from cave import Room
import random
import math
import utils

class Wumpus(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
    self.is_alive = True
    self.health = 3
  
  def eat_player(self, player:Entity):
    player.is_alive = False
    utils.print_style(f"Oh no, the Wumpus got you!", "FAILURE")

  def hit(self, player_index: int, available_rooms: list[Room]):
    self.health -= 1
    utils.print_style(f"You hit the wumpus! He has {self.health} remaining health.", "VICTORY")
    if self.health <= 0:
      self.is_alive = False
    else:     
      utils.print_style("The Wumpus retreats to another room...", "WARNING")
      adjacent_rooms = self.position.adjacent_rooms.copy()
      adjacent_rooms.remove(player_index)
      random_roll = random.random()
      adjacent_len = len(adjacent_rooms)
      new_room_index = adjacent_rooms[ math.floor(random_roll * (adjacent_len-1)) ]
      if config.DEBUG_MODE:
        utils.print_style(f"Possible rooms: {adjacent_rooms}", "DEBUG")
        utils.print_style(f"Random: {random_roll} || Adjacent Length: {adjacent_len} || New Room index: {new_room_index}", "DEBUG")
      for room in adjacent_rooms:
        if room == new_room_index:
          self.move(room)
      
  def missed(self, available_rooms: list[Room]):
    roll_move = random.random() > 0.25
    if roll_move:
      utils.print_style("The Wumpus stirred!", "WARNING")
      adjacent_rooms = self.position.adjacent_rooms
      if config.DEBUG_MODE:
        utils.print_style(f"Wumpus will choose from available rooms: {available_rooms}", "DEBUG")
        utils.print_style(f".. and adjacent rooms: {adjacent_rooms}", "DEBUG")
      new_room_index = adjacent_rooms[ math.floor(random.random() * len(adjacent_rooms)) ]
      for room in available_rooms:
        if room.index == new_room_index:
          self.move(room)
      utils.print_style("He moved to a new room...", "WARNING")
    else:
      utils.print_style("The Wumpus continues to snore...", "SPECIAL")