from __future__ import annotations
from cave import Room
from entity import Entity
from wumpus import Wumpus
import random
import utils

class Player(Entity):
  def __init__(self, name, arrows:int, initial_position: Room):
    super().__init__(initial_position)
    self.name = name
    self.arrows = arrows
    self.is_alive = True
    self.fire_arrow = False
  
  def move(self, desired_room: Room):
    if self.position.is_adjacent(desired_room):
      super().move(desired_room)
      utils.print_style(f"{self.name} moved into {self.position}.", "INTERACTION")
    else:
      utils.print_style(f"You aren't next to {desired_room}!", "WARNING")
  
  def in_same_room(self, other:Entity):
    return self.position.index == other.position.index

  def shoot(self, target_room: Room, wumpus: Wumpus, available_rooms: list[Room]):
    if self.arrows < 1:
      utils.print_style("You have no arrows remaining!", "FAILURE")
    elif target_room.index in self.position.adjacent_rooms:
      utils.print_style(f"Shooting arrow into {target_room}", "INTERACTION")
      if wumpus.position.index == target_room.index:
        self.arrows -= 1
        use_fire = self.fire_arrow
        self.fire_arrow = False
        if self.position.name == "Coal Mine":
          if random.random() > 0.50:
            if use_fire:
              utils.print_style("A firey arrow is let loose!", "SPECIAL")
              wumpus.hit(self.position.index, available_rooms, 2)
            else:
              wumpus.hit(self.position.index, available_rooms, 1)
          else:
            utils.print_style("Miss! Your can barely see a thing in here!", "FAILURE")
            wumpus.missed(available_rooms)
        else:
          if use_fire:
              utils.print_style("A firey arrow is let loose!", "SPECIAL")
              wumpus.hit(self.position.index, available_rooms, 2)
          else:
            wumpus.hit(self.position.index, available_rooms, 1)
      else:
        utils.print_style("Miss!", "FAILURE")
        self.arrows -= 1
        if target_room.is_adjacent(wumpus.position):
          wumpus.missed(available_rooms)
    else:
      utils.print_style(f"You selected an invalid room", "FAILURE")
    

  def __repr__(self):
    return f"Player: {self.name}, remaining arrows: {self.arrows}, position: {self.position}"