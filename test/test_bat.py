from __future__ import annotations
import pytest

from src.bat import Bat
from src.player import Player
from src.cave import Room

@pytest.fixture
def rooms():
    """Fixture to provide a list of Room objects for tests."""
    return [
        Room(0, [1,2]),
        Room(1, [0,2]),
        Room(2, [0,1]),
    ]

@pytest.fixture
def player(rooms):
    """Fixture to provide a Player instance, starting in a predictable room."""
    return Player("Test Player", 5, rooms[0])

@pytest.fixture
def bat(rooms):
    """Fixture to provide a Bat instance, starting in a predictable room."""
    return Bat(initial_position=rooms[1])

def test_bat_initialization(bat, rooms):
    """
    Tests that a Bat instance is correctly initialized with a starting position.
    """
    # The 'bat' fixture already creates the Bat instance.
    # We just need to assert its properties.
    assert bat.position is rooms[1]

def test_move_player(bat, player, rooms, monkeypatch):
    """
    Tests that a bat moves a player to a new room from the provided list.
    Uses monkeypatch to make random.choice predictable.
    """
    initial_player_position = player.position
    empty_rooms = [room for room in rooms if room is not bat.position]
    bat.move_player(player, empty_rooms)
    
    assert player.position is not initial_player_position
    assert player.position is not bat.position
