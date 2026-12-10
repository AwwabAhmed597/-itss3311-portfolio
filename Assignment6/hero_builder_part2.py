# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Awwab Ahmed
# Date: 10-12-26
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import re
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

    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# Validation functions using regex
def validate_name(name):
    return re.fullmatch(r"[A-Za-z ]+", name)


def validate_id(hero_id):
    return re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", hero_id)


def validate_email(email):
    return re.fullmatch(r"[\w.-]+@[\w.-]+\.\w+", email)

loaded_hero = False

try:
    with open("hero_save.txt", "r") as file:
        name = file.readline().strip()
        role = file.readline().strip()
        hero_id = file.readline().strip()
        email = file.readline().strip()

    choice = input(f"Saved hero found. Load {name}? (Y/N): ")

    if choice.upper() == "Y":
        print(f"Welcome back, {name} the {role}! (ID: {hero_id}, Email: {email})")
        loaded_hero = True

except FileNotFoundError:
    print("No saved hero found. Let's create one!")

if not loaded_hero:

    while True:
        name = input("Enter hero name: ")

        if validate_name(name):
            break

        print("Invalid name -- letters and spaces only. Try again.")

    use_default = input("Use default role (Warrior)? (Y/N): ")

    if use_default.upper() == "Y":
        role = "Warrior"
    else:
        role = input("Enter role: ")

    while True:
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")

        if validate_id(hero_id):
            break

        print("Invalid hero ID. Try again.")

    while True:
        email = input("Enter guild email: ")

        if validate_email(email):
            break

        print("Invalid email format. Try again.")

    print(f"{create_hero(name, role)} has entered the realm!")

    with open("hero_save.txt", "w") as file:
        file.write(name + "\n")
        file.write(role + "\n")
        file.write(hero_id + "\n")
        file.write(email + "\n")

    print("Hero saved!")
