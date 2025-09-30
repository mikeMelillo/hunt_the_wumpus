from room import Room

class Player:
  def __init__(self, name, arrows:int, initial_position: Room):
    self.name = name
    self.position = initial_position
    self.arrows = arrows
    self.is_alive = True
  
  def move(self, desired_room: Room):
    if self.position.is_adjacent(desired_room):
      self.position = desired_room
      print(f"{self.name} moved into {self.position}.")
    else:
      print(f"You aren't next to {desired_room}!")
  
  def shoot(self, target_room, wumpus):
    if self.arrows < 1:
      print("You have no arrows remaining!")
    elif target_room.index in self.position.adjacent_rooms:
      print(f"Shooting arrow into {target_room}")
      print(f"for debugging... {wumpus.position.index}")
      if wumpus.position.index == target_room.index:
        self.arrows -= 1
        wumpus.hit()
        print("A direct hit!")
      else:
        print("Oh no, you missed!")
        self.arrows -= 1
        wumpus.missed()
    else:
      print(f"You selected an invalid room")
    
    pass
    

  def __repr__(self):
    return f"Player: {self.name}, remaining arrows: {self.arrows}, position: {self.position}"