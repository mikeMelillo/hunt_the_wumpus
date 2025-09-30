from room import Room
from __future__ import annotations

class Entity:
  def __init__(self, initial_position:Room):
    self.position = initial_position
  
  def interact(self, other:Entity):
    pass
  
  def move(self):
    pass