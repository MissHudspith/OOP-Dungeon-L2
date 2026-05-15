# game.py  —  Dungeon Explorer
# Lesson 2: Inheritance & Encapsulation
 
 
# ── L1 classes  ───────────────────────────────────────────
 
class Room:
    """A location in the dungeon."""
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.items = []
        self.exits = {}
 
    def add_exit(self, direction, room):
        self.exits[direction] = room
 
    def describe(self):
        print(f"\n=== {self.name} ===")
        print(self.description)
        if self.exits:
            print(f"Exits: {list(self.exits.keys())}")
        else:
            print("There are no obvious exits.")
 
 
class Item:
    """An object that can exist in a room."""
    def __init__(self, name, description, can_take=True):
        self.name = name
        self.description = description
        self.can_take = can_take
 
    def describe(self):
        print(f"{self.name}: {self.description}")
 
 
class Player:
    """The player character."""
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.inventory = []
 
    def show_status(self):
        print(f"\n{self.name}  |  Health: {self.health}")
 
    def is_alive(self):
        return self.health > 0
 
 
# ── NEW: Enemy hierarchy ─────────────────────────────────────────────
 
class Enemy:
    """Base class for all enemies in the dungeon."""
 
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power   # _ = treat as private
 
    def is_alive(self):
        """Return True if this enemy still has health."""
        return self.health > 0
 
    def attack(self, target):
        """Deal damage to a target (e.g. a Player)."""
        target.health -= self.attack_power
        print(f"{self.name} attacks {target.name} for {self.attack_power} damage!")
 
    def describe(self):
        """Print this enemy's name and remaining health."""
        print(f"{self.name}  |  Health: {self.health}")
 
 
class Goblin(Enemy):
    """A weak but fast enemy. Steals gold when it attacks."""
 
    def __init__(self, name):
        super().__init__(name, health=30, attack_power=5)
        self.gold_stolen = 0
 
    def attack(self, target):
        """Steal gold in addition to dealing damage."""
        super().attack(target)
        self.gold_stolen += 2
        print(f"{self.name} also steals 2 gold! Total stolen: {self.gold_stolen}")
 
 
class Troll(Enemy):
    """A powerful, slow enemy that can regenerate health."""
 
    def __init__(self, name):
        super().__init__(name, health=80, attack_power=15)
        self.regen_rate = 5
 
    def regenerate(self):
        """Heal by the regen rate, up to a maximum of 80."""
        self.health = min(self.health + self.regen_rate, 80)
        print(f"{self.name} regenerates! Health: {self.health}")
 
 
# ── Set up the world ─────────────────────────────────────────────────
 
entrance = Room(
    "Dungeon Entrance",
    "A cold stone corridor. Torches flicker on the walls."
)
library = Room(
    "Ancient Library",
    "Dusty shelves line every wall."
)
vault = Room(
    "Treasure Vault",
    "Gold glints in the darkness. Something moves in the shadows."
)
 
entrance.add_exit('north', library)
library.add_exit('south', entrance)
library.add_exit('east', vault)
vault.add_exit('west', library)
 
rusty_key = Item('Rusty Key', 'An old iron key, heavily corroded.')
old_tome  = Item('Old Tome',  'A heavy book of forgotten spells.', can_take=False)
entrance.items.append(rusty_key)
library.items.append(old_tome)
 
player1 = Player("Asha")
goblin1 = Goblin("Grix")
troll1 = Troll("Morg")
 
vault.items.append(rusty_key)   # key was moved to the vault
 
# ── Demo ─────────────────────────────────────────────────────────────
 
entrance.describe()
player1.show_status()
goblin1.describe()
troll1.describe()
 
print('\n--- Goblin attacks! ---')
goblin1.attack(player1)
player1.show_status()
 
print('\n--- Goblin attacks again! ---')
goblin1.attack(player1)
player1.show_status()
 
print('\n--- Troll regenerates ---')
troll1.regenerate()
