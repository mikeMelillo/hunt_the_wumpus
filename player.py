from room import Room
from wumpus import Wumpus

class Player:
  def __init__(self, name, arrows:int, initial_position:Room):
    self.name = name
    self.position = initial_position
    self.arrows = arrows
    self.is_alive = True
  
  def move(self, desired_room: Room):
    if self.position.is_adjacent(desired_room):
      self.position = desired_room
      print(f"{self.name} moved into {self.position}.")
  
  def shoot(self, target_room: Room, wumpus: Wumpus):
    if self.arrows < 1:
      print("You have no arrows remaining!")
    if target_room.index in self.position.adjacent_rooms:
      print(f"Shooting arrow into {target_room}")
      if wumpus.position.index in target_room.adjacent_rooms:
        wumpus.hit()
      else:
        print("Oh no, you missed!")
        wumpus.missed()
    else:
      print(f"You selected an invalid room")
    
    pass
    

  def __repr__(self):
    return f"Player: {self.name}, remaining arrows: {self.arrows}, position: {self.position}"