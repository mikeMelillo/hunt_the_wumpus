import random
from player import Player
from wumpus import Wumpus
from bat import Bat
from pit import Pit
from cave import Room, cave

def new_turn(
    player:Player,
    wumpus:Wumpus,
    bats: list[Bat],
    pits: list[Pit],
    rooms: list[Room],
    available_rooms: list[Room]):
  
  if player.in_same_room(wumpus):
    wumpus.eat_player(player)
    return None
  for pit in pits:
    if player.in_same_room(pit):
      pit.player_fell_in(player)
      return None
  for bat in bats:
    if player.in_same_room(bat):
      bat.move_player(player, available_rooms)
      return None

  print(f"{player.name}, you are in {player.position}.")
  print(f"You may shoot or move. Adjacent rooms: {player.position.adjacent_rooms}")

  if player.position.is_adjacent(wumpus.position):
    print("You smell something horrid...")
  for pit in pits:
    if player.position.is_adjacent(pit.position):
      print("You feel a rushing breeze nearby")
  for bat in bats:
    if player.position.is_adjacent(bat.position):
      print("You hear a rustling")

  player_choice = input(f"Will you (1) move? or (2) shoot? Enter your choice: ")
  try:
    choice = int(player_choice)
    if choice == 1:
      room_choice = input(f"Which room will you move? You may choose from {player.position.adjacent_rooms}: ")
      new_room = rooms[int(room_choice)]
      player.move(new_room)
    elif choice == 2:
      target_choice = input(f"Which room will you shoot into? You may choose from {player.position.adjacent_rooms}: ")
      target = rooms[int(target_choice)]
      player.shoot(target, wumpus, available_rooms)
    else:
      print("Invalid selection.. please enter 1 or 2.")
      new_turn(player, wumpus, bats, pits, rooms, available_rooms)
  except ValueError:
    print("Invalid selection.. try again")
    new_turn(player, wumpus, bats, pits, rooms, available_rooms)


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
  print(f"Bat 1 is in {bat_1.position}")
  bat_room_2 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  bat_2 = Bat(bat_room_2)
  print(f"Bat 2 is in {bat_2.position}")
  bats = [bat_1, bat_2]

  pit_room_1 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  pit_1 = Pit(pit_room_1)
  print(f"Pit 1 is in {pit_1.position}")
  pit_room_2 = available_rooms.pop(round(random.random() * (len(available_rooms)-1)))
  pit_2 = Pit(pit_room_2)
  print(f"Pit 2 is in {pit_2.position}")
  pits = [pit_1, pit_2]

  print(f"{player} ... let the hunt begin!")

  turn_index = 0
  while player.is_alive and player.arrows > 0 and wumpus.is_alive:
    turn_index += 1
    print(f"I'm a debuggin cheater, the wumpus is in: {wumpus.position}")
    if turn_index == 1:
      print(f"Turn {turn_index}, the hunt begins...")
    else:
      print(f"Turn {turn_index}, the hunt continues...")
      print(f"{player.name} has {player.arrows} arrows remaining.")
    new_turn(player, wumpus, bats, pits, rooms, available_rooms)
  
  print(f"{player}")
  if wumpus.is_alive or player.arrows < 1 or not player.is_alive:
    print(f"You lose! The Wumpus was in {wumpus.position}!")
  else:
    print(f"You defeated the Wumpus, you win!!!")

if __name__ == "__main__":
  main()