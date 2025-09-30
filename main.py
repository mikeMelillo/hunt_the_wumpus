import random
from player import Player
from room import Room
from wumpus import Wumpus
from bat import Bat
from pit import Pit

cave = [[1, 4, 7], [0, 2, 9], [1, 3, 11], [2, 3, 13], [0, 3, 5], [4, 6, 14],
      [5, 7, 16], [0, 6, 8], [7, 9, 17], [1, 8, 10], [9, 11, 18], [2, 10, 12],
      [11, 13, 19], [3, 12, 14], [5, 13, 15], [14, 16, 19], [5, 15, 17],
      [8, 16, 18], [10, 17, 19], [12, 15, 18]]

def in_same_room(some, other):
  return some.position == other.position

def update_game(player:Player, wumpus:Wumpus, bats:list[Bat], pits:list[Pit], rooms: list[Room]):
  # tell the player where everything is and what they're doing
  pass

def player_loses(player:Player, wumpus:Wumpus, pits:list[Pit]):
  match_wumpus = in_same_room(player, wumpus)
  match_pits = False
  out_of_ammo = player.arrows == 0
  for pit in pits:
    if in_same_room(player, pit):
      match_pits = True
  return match_wumpus or match_pits or out_of_ammo

def place_npcs():
  pass

def new_turn(player:Player, wumpus:Wumpus, bats: list[Bat], pits: list[Pit], rooms: list[Room]):
  print(f"{player.name}, you are in {player.position}.")
  print(f"You may shoot or move. Adjacent rooms: {player.position.adjacent_rooms}")

  player_choice = input(f"Will you (1) move? or (2) shoot? Enter your choice: ")
  try:
    choice = int(player_choice)
    if choice == 1:
      room_choice = input(f"Which room will you shoot into? You may choose from {player.position.adjacent_rooms}: ")
      new_room = rooms[int(room_choice)]
      player.move(new_room)
    elif choice == 2:
      target_choice = input(f"Which room will you shoot into? You may choose from {player.position.adjacent_rooms}: ")
      target = rooms[int(target_choice)]
      player.shoot(target, wumpus)
    else:
      print("Invalid selection.. please enter 1 or 2.")
      new_turn(player, wumpus, bats, pits, rooms)
  except ValueError:
    print("Invalid selection.. try again")
    new_turn(player, wumpus, bats, pits, rooms)

def choice_move(player:Player):
  pass

def choice_shoot(player:Player):
  pass

def main():
  user_name = str(input("Welcome to Hunt the Wumpus! What is your name brave adventurer? "))
  user_arrows = input("And how many arrows would you like to start with? (default is 5) ")
  try:
    arrows = int(user_arrows)
    print(f"You chose: {arrows}.")
    if arrows > 5:
      print("wimp")
  except ValueError:
    print("invalid input, please enter a whole number")
  
  rooms = []
  for i in range(len(cave)):
    new_room = Room(i, cave[i])
    rooms.append(new_room)
    print(f"{new_room} added to rooms in cave.")

  available_rooms = rooms.copy()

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

  print(f"{player} ... let the hunt begin!")
  update_game(player, wumpus, [bat_1, bat_2], [pit_1, pit_2], rooms)

  turn_index = 0
  while player.is_alive and player.arrows > 0 and wumpus.is_alive:
    turn_index += 1
    print(f"I'm a debuggin cheater, the wumpus is in: {wumpus.position}")
    if turn_index == 1:
      print(f"Turn {turn_index}, the hunt begins...")
    else:
      print(f"Turn {turn_index}, the hunt continues...")
    new_turn(player, wumpus, bats, pits, rooms)
  
  print("The game is over!")
  if wumpus.is_alive or player.arrows < 1 or not player.is_alive:
    print(f"You lose! The Wumpus was in {wumpus.position}!")
  else:
    print(f"You defeated the Wumpus, you win!!!")

if __name__ == "__main__":
  main()