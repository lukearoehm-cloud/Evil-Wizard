class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        opponent.health -= self.attack_power
        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    def heal(self, amount=25):
        if self.health < self.max_health:
            self.health += amount
            if self.health > self.max_health:
                self.health = self.max_health
            print(f"{self.name} heals for {amount} health! Current health: {self.health}/{self.max_health}")
        else:
            print(f"{self.name} is already at full health!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")


class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def special_ability(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} uses **Power Slash** for {damage} massive damage!")


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def special_ability(self, opponent):
        damage = self.attack_power + 25
        opponent.health -= damage
        print(f"{self.name} casts **Fireball** for {damage} damage!")


class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=28)

    def special_ability(self, opponent):
        damage = int(self.attack_power * 1.8)
        opponent.health -= damage
        print(f"{self.name} shoots a **Multi-Shot** for {damage} damage!")


class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=22)

    def special_ability(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{self.name} strikes with **Holy Smite** for {damage} damage!")
        self.health += 15
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} is blessed and heals 15 health!")


class Necromancer(Character):
    def __init__(self, name):
        super().__init__(name, health=95, attack_power=32)   # Low health, high magic power

    def special_ability(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage
        heal_amount = 18
        
        print(f"{self.name} channels dark magic and uses **Life Drain** for {damage} damage!")
        
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")
            return
            
        self.health += heal_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"The dark energy flows back! {self.name} steals {heal_amount} health.")


class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=18)

    def regenerate(self):
        if self.health < self.max_health:
            self.health += 6
            if self.health > self.max_health:
                self.health = self.max_health
            print(f"{self.name} regenerates 6 health! Current health: {self.health}/{self.max_health}")


def create_character():
    print("\n=== Choose your character class ===")
    print("1. Warrior  (High health, strong melee)")
    print("2. Mage     (High damage spellcaster)")
    print("3. Archer   (Balanced ranged attacker)")
    print("4. Paladin  (Tank + holy healing)")
    print("5. Necromancer (Dark magic + life drain)")

    class_choice = input("Enter the number of your class choice: ").strip()
    name = input("Enter your character's name: ").strip()

    if not name:
        name = "Hero"

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    elif class_choice == '5':
        return Necromancer(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)


def battle(player, wizard):
    print(f"\nA powerful Evil Wizard appears! Prepare for battle, {player.name}!\n")

    while wizard.health > 0 and player.health > 0:
        print("\n" + "="*45)
        print("--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")
        print("="*45)

        choice = input("Choose an action: ").strip()

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            player.special_ability(wizard)
        elif choice == '3':
            player.heal(25)
        elif choice == '4':
            player.display_stats()
            continue
        else:
            print("Invalid choice. Try again.")
            continue

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            player.health = 0
            print(f"\n{player.name} has been defeated... The Dark Wizard wins.")
            break

    if wizard.health <= 0:
        print(f"\n🎉 Victory! The wizard {wizard.name} has been defeated by {player.name}! 🎉")
        player.display_stats()


def main():
    print("Welcome to the Hero vs Evil Wizard Battle!")
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)


if __name__ == "__main__":
    main()