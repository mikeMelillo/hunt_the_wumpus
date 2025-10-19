from __future__ import annotations
import src.config as config
from src.entity import Entity
from src.cave import Room
import random
import math
import src.utils as utils

class Wumpus(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
    self.is_alive = True
    self.health = 3
  
  def eat_player(self, player:Entity):
    player.is_alive = False
    utils.print_style(f"Oh no, the Wumpus got you!", "FAILURE")

  def hit(self, player_index: int, available_rooms: list[Room], damage: int = 1):
    self.health -= damage
    utils.print_style(f"You hit the wumpus! He has {self.health} remaining health.", "VICTORY")
    if self.health <= 0:
      self.is_alive = False
    else:     
      utils.print_style("The Wumpus retreats to another room...", "WARNING")
      random_roll = random.random()
      for i in range(len(available_rooms)):
        if i == player_index:
          available_rooms.pop(i)
      available_len = len(available_rooms)
      new_room = available_rooms[ math.floor(random_roll * (available_len-1)) ]
      if config.DEBUG_MODE:
        utils.print_style(f"Possible rooms: {available_rooms}", "DEBUG")
        utils.print_style(f"Random: {random_roll} || Adjacent Length: {available_len} || New Room index: {new_room}", "DEBUG")
      self.move(new_room)

      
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