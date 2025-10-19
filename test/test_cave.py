from __future__ import annotations
import pytest

from src.cave import Room
from src.player import Player
from src.wumpus import Wumpus
from src.pit import Pit

@pytest.fixture
def rooms():
    """Fixture to provide a list of Room objects for tests."""
    return [
        Room(0, [1,2,3]),
        Room(1, [0,2]),
        Room(2, [0,1]),
        Room(3, [0])
    ]

@pytest.fixture
def player(rooms):
   return Player("Test Player", 5, rooms[0])

@pytest.fixture
def wumpus(rooms):
   return Wumpus(rooms[1])

@pytest.fixture
def pit(rooms):
   return Pit(rooms[2])

@pytest.fixture
def palace():
   return Room(4,[0],"Palace of Wonders")

@pytest.fixture
def ruby_spire():
   return Room(5,[0],"Ruby Spire")

@pytest.fixture
def emerald_temple():
   return Room(6,[0],"Emerald Temple")



def test_adjacent_rooms(rooms):
  assert rooms[0].is_adjacent(rooms[1])
  assert rooms[0].is_adjacent(rooms[2])
  
  assert rooms[1].is_adjacent(rooms[0])
  assert rooms[1].is_adjacent(rooms[2])
  
  assert rooms[2].is_adjacent(rooms[0])
  assert rooms[2].is_adjacent(rooms[1])
  
  assert rooms[0].is_adjacent(rooms[3])
  assert not rooms[1].is_adjacent(rooms[3])
  assert not rooms[2].is_adjacent(rooms[3])


def test_palace_of_wonders(palace, player, wumpus, pit, capsys):
  """Tests the Palace of Wonders' special ability and output."""
  assert palace.charged
  palace.call_special(player, wumpus, [pit])
  capture = capsys.readouterr()
  assert f"The wumpus is currently in {wumpus.position}" in capture.out
  assert not palace.charged

def test_ruby_spire(ruby_spire, player, wumpus, pit, capsys):
  """Tests the Ruby Spire's special ability and output."""
  assert ruby_spire.charged
  assert not player.fire_arrow
  ruby_spire.call_special(player, wumpus, [pit])
  capture = capsys.readouterr()
  assert "Your next arrow is dipped in flame" in capture.out
  assert player.fire_arrow
  assert not ruby_spire.charged

def test_emerald_temple(emerald_temple, player, wumpus, pit, capsys):
  """Tests the Emerald Temple's special ability and output."""
  assert emerald_temple.charged
  assert not pit.is_filled
  emerald_temple.call_special(player, wumpus, [pit])
  capture = capsys.readouterr()
  assert "The pits have been covered over by emerald paths!" in capture.out
  assert pit.is_filled
  assert not emerald_temple.charged

def test_uncharged_room_call(ruby_spire, player, wumpus, pit, capsys):
  """Tests that calling an uncharged room does nothing."""
  assert ruby_spire.charged
  ruby_spire.charged = False
  ruby_spire.call_special(player, wumpus, [])
  capture = capsys.readouterr()
  assert f"{ruby_spire} is no longer charged..." in capture.out
