import random
import os

def roll_dice(min_val=1, max_val=6):
    return random.randint(min_val, max_val)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')