from __future__ import annotations
from player import Player
from cave import Room
from entity import Entity
import utils

class Pit(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
  
  def player_fell_in(self, player:Player):
    player.is_alive = False
    utils.print_style("You fell into a bottomless pit...", "FAILURE")