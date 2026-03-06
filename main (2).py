# ============================================================
#  U3B1 — OOP Intro Activity: RPG Guild Manager
#  Principles of Computing | Unit 03 - OOP Foundations
# ============================================================
#  In this activity, you'll build an RPG Guild Management
#  system from scratch using classes, __init__, and self.
#
#  TOTAL: 15 points (7 tasks)
#
#  HOW TO TEST: Run your file after each task. Compare your
#  output to the expected output shown in the comments.
#  Your output should match EXACTLY.
# ============================================================


# ============================================================
# TASK 1: Create the Hero class (2 pts)
# ============================================================
# Define a class called Hero with an __init__ that takes:
#   Parameters: name, role, level, hp
#   Default attributes:
#     - xp = 0
#     - is_alive = True
#
# Then create these 4 heroes and print each one's info:
#   - "Aria",    "Mage",     5,  80
#   - "Kael",    "Warrior",  7,  150
#   - "Mira",    "Healer",   4,  90
#   - "Dax",     "Rogue",    6,  100
#
# Print format for each: "name (role) — Lv.level | HP: hp | XP: xp"

print("=" * 55)
print("TASK 1: Heroes")
print("=" * 55)

# YOUR CODE HERE
class Hero:
    def __init__(self, name, role, level, hp):
        self.xp = 0
        self.is_alive = True
        self.name = name
        self.role = role
        self.level = level
        self.hp = hp

aria = Hero("Aria", "Mage", 5, 80)
kael = Hero("Kael", "Warrior", 7, 150)
mira = Hero("Mira", "Healer", 4, 90)
dax = Hero("Dax", "Rogue", 6, 100)

print(f"{aria.name} ({aria.role}) - Lv.{aria.level} | HP: {aria.hp} | XP: {aria.xp}")
print(f"{kael.name} ({kael.role}) - Lv.{kael.level} | HP: {kael.hp} | XP: {kael.xp}")
print(f"{mira.name} ({mira.role}) - Lv.{mira.level} | HP: {mira.hp} | XP: {mira.xp}")
print(f"{dax.name} ({dax.role}) - Lv.{dax.level} | HP: {dax.hp} | XP: {dax.xp}")

# Expected Output:
# =======================================================
# TASK 1: Heroes
# =======================================================
# Aria (Mage) — Lv.5 | HP: 80 | XP: 0
# Kael (Warrior) — Lv.7 | HP: 150 | XP: 0
# Mira (Healer) — Lv.4 | HP: 90 | XP: 0
# Dax (Rogue) — Lv.6 | HP: 100 | XP: 0


# ============================================================
# TASK 2: Create the Weapon class (2 pts)
# ============================================================
# Define a class called Weapon with an __init__ that takes:
#   Parameters: name, damage, weapon_type
#   Default attributes:
#     - is_enchanted = False
#     - enchant_level = 0
#
# Then create these 4 weapons and print each one's info:
#   - "Flame Sword",    45, "Melee"
#   - "Frost Staff",    60, "Magic"
#   - "Shadow Dagger",  35, "Melee"
#   - "Thunder Bow",    50, "Ranged"
#
# Print format: "name (weapon_type) — damage DMG | Enchanted: is_enchanted"

print("\n" + "=" * 55)
print("TASK 2: Weapons")
print("=" * 55)

# YOUR CODE HERE

class Weapon:
    def __init__(self, name, damage, weapon_type):
        self.name = name
        self.damage = damage
        self.weapon_type = weapon_type
        self.is_enhanced = False
        self.enchant_level = 0

flame_sword = Weapon("Flame Sword", 45, "Melee")
frost_staff = Weapon("Frost Staff", 60, "Magic")
shadow_dagger = Weapon("Shadow Dagger", 35, "Melee")
thunder_bow = Weapon("Thunder Bow", 50, "Ranged")

print(f"{flame_sword.name} ({flame_sword.weapon_type}) - DMG: {flame_sword.damage} | enchanted: {flame_sword.is_enhanced}")
print(f"{frost_staff.name} ({frost_staff.weapon_type}) - DMG: {frost_staff.damage} | enchanted: {frost_staff.is_enhanced}")
print(f"{shadow_dagger.name} ({shadow_dagger.weapon_type}) - DMG: {shadow_dagger.damage} | enchanted: {shadow_dagger.is_enhanced}")
print(f"{thunder_bow.name} ({thunder_bow.weapon_type}) - DMG: {thunder_bow.damage} | enchanted: {thunder_bow.is_enhanced}")


# Expected Output:
# =======================================================
# TASK 2: Weapons
# =======================================================
# Flame Sword (Melee) — 45 DMG | Enchanted: False
# Frost Staff (Magic) — 60 DMG | Enchanted: False
# Shadow Dagger (Melee) — 35 DMG | Enchanted: False
# Thunder Bow (Ranged) — 50 DMG | Enchanted: False


# ============================================================
# TASK 3: Create the Potion class (2 pts)
# ============================================================
# Define a class called Potion with an __init__ that takes:
#   Parameters: name, effect, potency
#   Default attributes:
#     - quantity = 1
#
# Create these 3 potions:
#   - "Elixir of Life",   "heal",   50
#   - "Mana Surge",       "mana",   30
#   - "Berserk Brew",     "attack", 20
#
# After creating them, set the Elixir's quantity to 3
# and the Mana Surge's quantity to 5.
#
# Print format: "name (xquantity) — effect +potency"

print("\n" + "=" * 55)
print("TASK 3: Potions")
print("=" * 55)

# YOUR CODE HERE

class Potions:
    def __init__(self, name, effect, potency):
        self.name = name
        self.effect = effect
        self.potency = potency
        self.quantity = 1

elixir_of_life = Potions("Elixir of Life", "heal", 50)
mana_surge = Potions("Mana Surge", "mana", 30)
berserk_brew = Potions("Berserk Brew", "attack", 20)

elixir_of_life.quantity = 3
mana_surge.quantity = 5

print(f"{elixir_of_life.name} ({elixir_of_life.quantity}) - {elixir_of_life.effect} +{elixir_of_life.potency}")
print(f"{mana_surge.name} ({mana_surge.quantity}) - {mana_surge.effect} +{mana_surge.potency}")
print(f"{berserk_brew.name} ({berserk_brew.quantity}) - {berserk_brew.effect} +{berserk_brew.potency}")


# Expected Output:
# =======================================================
# TASK 3: Potions
# =======================================================
# Elixir of Life (x3) — heal +50
# Mana Surge (x5) — mana +30
# Berserk Brew (x1) — attack +20


# ============================================================
# TASK 4: Party Roster — Objects in Lists (2 pts)
# ============================================================
# Using the 4 heroes you created in Task 1:
#
# a) Store all 4 heroes in a list called 'party'
#
# b) Loop through the party and print each hero
#    Format: "  [number] name — role (Lv.level)"
#    Number starts at 1
#
# c) Find and print the hero with the HIGHEST hp
#    Format: "Tank: name with hp HP"
#
# d) Calculate and print the total HP of the entire party
#    Format: "Total Party HP: total"

print("\n" + "=" * 55)
print("TASK 4: Party Roster")
print("=" * 55)

# YOUR CODE HERE

party = [aria, kael, mira, dax]

for number, hero in enumerate(party):
    print(f"[{number + 1}] {hero.name} - {hero.role} (Lv.{hero.level})")

max_hp_hero = max(party, key=lambda h: h.hp)
print(f"Tank: {max_hp_hero.name} ({max_hp_hero.hp} HP)")

total_hp = 0
for hero in party:
    total_hp += hero.hp

print(f"Total Party HP: {total_hp}")