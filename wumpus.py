from room import Room
from player import Player

class Wumpus:
  def __init__(self, initial_position:Room):
    self.position = initial_position
    self.is_alive = True
  
  def eat_player(self, player:Player):
    player.is_alive = False
    print(f"Oh no, the Wumpus got you!")

  def hit(self):
    self.is_alive = False

  def missed(self):
    pass