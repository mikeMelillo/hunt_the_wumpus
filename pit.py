from cave import Room
from entity import Entity

class Pit(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
  
  def player_fell_in(self, player:Entity):
    player.is_alive = False
    print("You fell into a bottomless pit...")