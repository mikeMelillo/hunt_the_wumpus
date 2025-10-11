from __future__ import annotations
import sys
import src.config as config

config.DEBUG_MODE = "--debug" in sys.argv

import random
from src.cave import Room, default_room_name
from src.wumpus import Wumpus
from src.player import Player
from src.bat import Bat
from src.pit import Pit
import src.utils as utils

def new_turn(
    player:Player,
    wumpus:Wumpus,
    bats: list[Bat],
    pits: list[Pit],
    rooms: list[Room],
    available_rooms: list[Room]):
  
  utils.print_style(f"{player.name}, you are in {player.position}.", "USER_INPUT")
  utils.print_style(f"You may shoot or move. Adjacent rooms: {player.position.adjacent_rooms}", "USER_INPUT")

  if player.position.is_adjacent(wumpus.position):
    utils.print_style(f"You smell something horrid...", "WARNING")
  for pit in pits:
    if player.position.is_adjacent(pit.position):
      utils.print_style(f"You feel a rushing breeze nearby", "WARNING")
  for bat in bats:
    if player.position.is_adjacent(bat.position):
      utils.print_style(f"You hear a rustling", "WARNING")
  
  if config.DEBUG_MODE:
    utils.print_style(f"Player is in: {player.position.name}", "DEBUG")

  if player.position.name != default_room_name:
    utils.print_style(f"You are in {player.position.name}. You may choose to use it's special ability, if it hasn't been already used.", "SPECIAL")
    player_choice = input(f"{utils.styles["SPECIAL"]}Will you (1) move, (2) shoot, or (3) invoke the room's power? Enter your choice: {utils.styles["USER_INPUT"]}")
  else:
    player_choice = input(f"{utils.styles["SPECIAL"]}Will you (1) move? or (2) shoot? Enter your choice: {utils.styles["USER_INPUT"]}")
  try:
    choice = int(player_choice)
    if choice == 1:
      room_choice = input(f"{utils.styles["SPECIAL"]}Which room will you move? You may choose from {utils.styles["USER_INPUT"]}{player.position.adjacent_rooms}: {utils.styles["RESET"]}")
      new_room = rooms[int(room_choice)]
      player.move(new_room)
      return None
    elif choice == 2:
      target_choice = input(f"{utils.styles["SPECIAL"]}Which room will you shoot into? You may choose from {utils.styles["USER_INPUT"]}{player.position.adjacent_rooms}: {utils.styles["RESET"]}")
      target = rooms[int(target_choice)]
      player.shoot(target, wumpus, available_rooms)
      return None
    elif choice == 3 and player.position.name != default_room_name:
      if config.DEBUG_MODE:
        utils.print_style(f"Special room call for: {player.position}, it is {player.position.charged} and has {player.position.name}", "DEBUG")
      player.position.call_special(player, wumpus, pits)
    else:
      utils.print_style(f"Invalid selection.. please enter 1 or 2.", "FAILURE")
      new_turn(player, wumpus, bats, pits, rooms, available_rooms)
      return None
  except ValueError:
    utils.print_style("Invalid selection.. try again", "FAILURE")
    if config.DEBUG_MODE:
      utils.print_style(ValueError, "DEBUG")
    new_turn(player, wumpus, bats, pits, rooms, available_rooms)


def main():
  if config.DEBUG_MODE:
    utils.print_style("----DEBUG MODE ACTIVE----", "DEBUG")
  user_name = str(input(f"{utils.styles["USER_INPUT"]}Welcome to Hunt the Wumpus! What is your name brave adventurer? {utils.styles["RESET"]}"))
  user_arrows = input(f"{utils.styles["USER_INPUT"]}And how many arrows would you like to start with? (default is 5) {utils.styles["RESET"]}")
  try:
    arrows = int(user_arrows)
    utils.print_style(f"You chose: {arrows}.", "INTERACTION")
    if arrows > 5:
      utils.print_style("wimp", "SPECIAL")
  except ValueError:
    utils.print_style("invalid input, please enter a whole number", "FAILURE")
  
  rooms = []
  normal_rooms = []
  for i in range(len(config.cave)):
    new_room = Room(i, config.cave[i])
    rooms.append(new_room)
    if new_room.name == default_room_name:
      normal_rooms.append(new_room)
    if(config.DEBUG_MODE):
      utils.print_style(f"{new_room} added to rooms in cave.", "DEBUG")

  available_rooms = normal_rooms.copy()
  if(config.DEBUG_MODE):
    utils.print_style(normal_rooms, "DEBUG")

  player = Player(user_name, arrows, available_rooms.pop(0))
  
  wumpus_room = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  wumpus = Wumpus(wumpus_room)

  bat_room_1 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  bat_1 = Bat(bat_room_1)
  bat_room_2 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  bat_2 = Bat(bat_room_2)
  bats = [bat_1, bat_2]

  pit_room_1 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  pit_1 = Pit(pit_room_1)
  pit_room_2 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  pit_2 = Pit(pit_room_2)
  pits = [pit_1, pit_2]

  if config.DEBUG_MODE:
    utils.print_style(f"Bat 1 is in {bat_1.position}", "DEBUG")
    utils.print_style(f"Bat 2 is in {bat_2.position}", "DEBUG")
    utils.print_style(f"Pit 1 is in {pit_1.position}", "DEBUG")
    utils.print_style(f"Pit 2 is in {pit_2.position}", "DEBUG")

  utils.print_style(f"{player} ... good luck!", "SPECIAL")

  turn_index = 0
  while player.is_alive and player.arrows > 0 and wumpus.is_alive:
    
    break_while = False
    if player.in_same_room(wumpus):
      wumpus.eat_player(player)
      break_while = True
    for pit in pits:
      if player.in_same_room(pit):
        pit.player_fell_in(player)
        if not player.is_alive:
          break_while = True
    for bat in bats:
      if player.in_same_room(bat):
        bat.move_player(player, available_rooms)
        break
    
    if break_while:
      break

    turn_index += 1
    if turn_index == 1:
      utils.print_style(f"Turn {turn_index}, the hunt begins...", "SPECIAL")
    else:
      utils.print_style(f"Turn {turn_index}, the hunt continues...", "SPECIAL")
      utils.print_style(f"{player.name} has {player.arrows} arrows remaining.", "SPECIAL")
    if config.DEBUG_MODE:
      utils.print_style(f"{utils.styles["DEBUG"]}I'm a debuggin cheater, the wumpus is in: {wumpus.position}", "DEBUG")
    new_turn(player, wumpus, bats, pits, rooms, available_rooms)
  
  if not wumpus.is_alive and player.is_alive:
    utils.print_style(f"{player}", "VICTORY")
    utils.print_style(f"You defeated the Wumpus, you win!!!", "VICTORY")
  elif wumpus.is_alive or player.arrows < 1 or not player.is_alive:
    utils.print_style(f"{player}", "FAILURE")
    utils.print_style(f"You lose! The Wumpus was in {wumpus.position}!", "FAILURE")
  else:
    utils.print_style("I don't even know how you got here... don't do that please. You'll make the wumpus sad.", "SPECIAL")
    

if __name__ == "__main__":
  main()