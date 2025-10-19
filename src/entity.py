from __future__ import annotations
from src.cave import Room

class Entity:
  def __init__(self, initial_position:Room):
    self.position = initial_position
  
  def move(self, desired_room: Room):
    self.position = desired_room