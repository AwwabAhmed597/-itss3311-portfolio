# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Awwab Ahmed
# Date: 10-3-2026
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================


import random

def create_hero(name, role="Warrior"):
    return f"{name} the {role}"


def roll_damage(weapon, bonus=0):
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus
    message = f"{weapon} deals {base_damage} + {bonus} bonus = {total_damage} damage!"
    return total_damage, message


def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100

    # The character only levels up when their XP reaches the amount needed.
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level


playing = True

while playing:
    print()
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter hero name: ")
        use_default = input("Use default role (Warrior)? (Y/N): ")

        if use_default.upper() == "Y":
            print(f"{create_hero(name)} has entered the realm!")
        else:
            role = input("Enter role: ")
            print(f"{create_hero(name, role)} has entered the realm!")

    elif choice == "2":
        weapon = input("Enter weapon: ")
        use_default = input("Use default bonus (0)? (Y/N): ")

        if use_default.upper() == "Y":
            total, message = roll_damage(weapon)
            print(message)
        else:
            bonus = int(input("Enter bonus: "))
            total, message = roll_damage(weapon, bonus)
            print(message)

    elif choice == "3":
        current_level = int(input("Enter current level: "))
        use_default = input("Use default XP gain (50)? (Y/N): ")

        if use_default.upper() == "Y":
            new_level = level_up(current_level)

            if new_level > current_level:
                print(f"Level up! You are now level {new_level}.")
            else:
                print(f"Not enough XP to level up. Still level {current_level}.")

        else:
            xp_earned = int(input("Enter XP gain: "))
            new_level = level_up(current_level, xp_earned)

            if new_level > current_level:
                print(f"Level up! You are now level {new_level}.")
            else:
                print(f"Not enough XP to level up. Still level {current_level}.")

    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False

    else:
        print("Invalid option. Please try again.")
