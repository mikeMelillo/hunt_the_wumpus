from __future__ import annotations
from src.player import Player
from src.cave import Room
from src.entity import Entity
import src.utils as utils

class Pit(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
    self.is_filled = False

  def player_fell_in(self, player:Player):
    if not self.is_filled:
      player.is_alive = False
      utils.print_style("You fell into a bottomless pit...", "FAILURE")
    else:
      utils.print_style("You cross the emerald path above the pit!", "EMERALD")

  def cover(self):
    self.is_filled = True