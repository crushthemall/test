#!/usr/bin/env python3
import random
import sys
import time

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}
        self.items = []
        self.enemy = None

    def add_exit(self, direction, room):
        self.exits[direction] = room

    def add_item(self, item):
        self.items.append(item)

    def set_enemy(self, enemy):
        self.enemy = enemy

    def get_exit(self, direction):
        return self.exits.get(direction)

    def __str__(self):
        return f"{self.name}\n{self.description}"

class Character:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.damage = damage

    def is_alive(self):
        return self.hp > 0

    def attack(self, target):
        dmg = random.randint(1, self.damage)
        target.take_damage(dmg)
        return dmg

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp < 0:
            self.hp = 0

class Player(Character):
    def __init__(self, name):
        super().__init__(name, hp=100, damage=15)
        self.inventory = []
        self.current_room = None

    def move(self, direction):
        if direction in self.current_room.exits:
            self.current_room = self.current_room.exits[direction]
            print(f"You moved {direction}.")
            return True
        else:
            print("You can't go that way.")
            return False

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

class Enemy(Character):
    def __init__(self, name, hp, damage, xp_value):
        super().__init__(name, hp, damage)
        self.xp_value = xp_value

class Game:
    def __init__(self):
        self.player = None
        self.running = True

    def setup(self):
        print("Welcome to the Dungeon of Doom!")
        name = input("Enter your hero's name: ")
        self.player = Player(name)

        # Create Rooms
        start_room = Room("Entrance Hall", "A large, dimly lit hall. Dust covers everything.")
        armory = Room("Old Armory", "Racks of rusted weapons line the walls.")
        library = Room("Library", "Scrolls and books are scattered everywhere.")
        treasure_room = Room("Treasure Chamber", "A golden glow emanates from the center of the room.")

        # Connect Rooms
        start_room.add_exit("north", armory)
        armory.add_exit("south", start_room)
        armory.add_exit("east", library)
        library.add_exit("west", armory)
        library.add_exit("north", treasure_room)

        # Add Items and Enemies
        armory.add_item("Potion")
        library.set_enemy(Enemy("Skeleton", 30, 5, 10))
        treasure_room.set_enemy(Enemy("Dragon Guardian", 80, 10, 50))

        self.player.current_room = start_room

    def print_location(self):
        print("\n" + "="*30)
        print(self.player.current_room)
        print("="*30)
        if self.player.current_room.items:
            print("Items here:", ", ".join(self.player.current_room.items))
        if self.player.current_room.enemy:
            print(f"Enemy here: {self.player.current_room.enemy.name} (HP: {self.player.current_room.enemy.hp})")

    def handle_input(self):
        cmd = input("\nWhat do you want to do? ").lower().split()
        if not cmd:
            return

        action = cmd[0]

        if action in ["n", "north"]:
            self.player.move("north")
        elif action in ["s", "south"]:
            self.player.move("south")
        elif action in ["e", "east"]:
            self.player.move("east")
        elif action in ["w", "west"]:
            self.player.move("west")
        elif action == "look":
            self.print_location()
        elif action == "status":
            print(f"Name: {self.player.name}")
            print(f"HP: {self.player.hp}/{self.player.max_hp}")
            print(f"Inventory: {', '.join(self.player.inventory)}")
        elif action == "take":
            if len(cmd) > 1:
                item_name = cmd[1].capitalize() # Simple parsing
                # In a real game, logic would be more complex
                if item_name == "Potion" and "Potion" in self.player.current_room.items:
                     self.player.current_room.items.remove("Potion")
                     self.player.inventory.append("Potion")
                     print("You picked up a Potion.")
                else:
                    print("You can't take that.")
            else:
                print("Take what?")
        elif action == "use":
            if "Potion" in self.player.inventory:
                self.player.inventory.remove("Potion")
                self.player.heal(20)
                print("You used a Potion and healed 20 HP.")
            else:
                print("You don't have a Potion.")
        elif action == "attack":
            enemy = self.player.current_room.enemy
            if enemy:
                dmg = self.player.attack(enemy)
                print(f"You hit {enemy.name} for {dmg} damage!")
                if enemy.is_alive():
                    e_dmg = enemy.attack(self.player)
                    print(f"{enemy.name} hit you for {e_dmg} damage!")
                else:
                    print(f"You defeated {enemy.name}!")
                    self.player.current_room.enemy = None
                    if self.player.current_room.name == "Treasure Chamber":
                        print("\nCongratulations! You found the treasure and won the game!")
                        self.running = False
            else:
                print("There is nothing to attack here.")
        elif action in ["q", "quit", "exit"]:
            print("Thanks for playing!")
            self.running = False
        elif action == "help":
            print("Commands: north, south, east, west, look, status, take [item], use, attack, quit")
        else:
            print("I don't understand that command.")

    def run(self):
        self.setup()
        while self.running and self.player.is_alive():
            self.print_location()
            self.handle_input()

        if not self.player.is_alive():
            print("\nYou have died. Game Over.")

if __name__ == "__main__":
    game = Game()
    game.run()
