class Character:
    default_attack_power = 10

    def __init__(self, name, health, attack_power, defense):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.defense = defense

    def attack(self, other_character):
        if not self.is_alive():
            print(f"{self.name} is already defeated and {other_character.name} wins")
            return
        if not other_character.is_alive():
            print(f"{other_character.name} is already defeated and {self.name} wins")
            return

        damage = max(0, self.attack_power - other_character.defense)
        other_character.take_damage(damage)
        self.attack_power += self.default_attack_power
        other_character.attack_power -= self.default_attack_power

    def take_damage(self, amount):
        if self.is_alive():
            self.health = max(0, self.health - amount)

    def is_alive(self):
        return self.health > 0

    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Health: {self.health}\n"
            f"Attack power: {self.attack_power}\n"
            f"Defense: {self.defense}"
        )


class Warrior(Character):
    def attack(self, other_character):
        super().attack(other_character)
        self.attack_power += 5


class Mage(Character):
    def attack(self, other_character):
        super().attack(other_character)
        self.attack_power *= 1.5


class Archer(Character):
    def attack(self, other_character):
        super().attack(other_character)
        self.attack_power += 2


warrior = Warrior("Thor", 120, 25, 10)
print(warrior)
mage = Mage("Merlin", 80, 35, 5)
print(mage)
archer = Archer("Robin", 100, 20, 8)
# print(archer)
warrior.attack(mage)
# print(warrior)
# print(mage)
mage.attack(warrior)
# print(warrior)
# print(mage)
archer.attack(mage)
# print(archer)
# print(mage)
warrior.attack(mage)
# print(warrior)
# print(mage)
mage.attack(warrior)
# print(warrior)
# print(mage)
warrior.attack(mage)
# print(warrior)
# print(mage)
mage.attack(warrior)
# print(warrior)
# print(mage)
