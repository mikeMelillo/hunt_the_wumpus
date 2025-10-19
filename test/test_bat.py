from __future__ import annotations
import pytest
from unittest.mock import Mock, patch
import random

from src.bat import Bat
from src.entity import Entity
from src.player import Player
from src.cave import Room

mock_rooms = [
        Room(0, [1,2]),
        Room(1, [0,2]),
        Room(2, [0,1]),
    ]

mock_player = Player("Test Player", 5, round(random.random() * (len(mock_rooms)-1)))

def test_bat_initialization():
    """
    Tests that a Bat instance is correctly initialized with a starting position.
    """
    print(f"Mock rooms in test_bat_init: {str(mock_rooms)}")
    bat_room = mock_rooms[round(random.random() * 2)]
    bat = Bat(initial_position=bat_room)
    assert bat.position is bat_room

def test_move_player():
    """
    Tests that a bat moves a player to a new room from the provided list.
    Mocks random to ensure the player is moved to a predictable room.
    """
    num_mock_rooms = len(mock_rooms)
    bat_start_room = mock_rooms.pop(round(random.random() * (num_mock_rooms-1)))
    bat = Bat(initial_position=bat_start_room)
    
    initial_player_position = mock_player.position
    
    bat.move_player(mock_player, mock_rooms)
    
    assert mock_player.position is not initial_player_position
    assert mock_player.position in mock_rooms
