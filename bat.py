from cave import Room, cave
from entity import Entity
import random
import math

class Bat(Entity):
  def __init__(self, initial_position:Room):
    super().__init__(initial_position)
  
  def move_player(self, player:Entity, empty_rooms: list[Room]):
    print("Who knows where the bat will take you...")
    print(f"Potential rooms... {empty_rooms}")
    roll_room = empty_rooms[ math.floor(random.random() * len(empty_rooms)) ]
    player.position = roll_room
