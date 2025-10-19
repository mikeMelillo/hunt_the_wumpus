from __future__ import annotations
import src.config as config
from src.cave import Room
from src.entity import Entity
import random
import math
import src.utils as utils

class Bat(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
  
  def move_player(self, player:Entity, empty_rooms: list[Room]):
    utils.print_style("Who knows where the bat will take you...", "WARNING")
    if config.DEBUG_MODE:
      utils.print_style(f"Potential rooms... {empty_rooms}", "DEBUG")
    roll_room = empty_rooms[ math.floor(random.random() * (len(empty_rooms)-1)) ]
    player.position = roll_room
