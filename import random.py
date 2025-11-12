'''
import random.PY: Ett spel där man gissar ett hemligt number.

__author__  = "Lukas Garpö"
__version__ = "1.0.0"
__email__   = "Lukas.Garpö@elev.ga.dbgy.se"
'''

import random
from COLORS import bcolors

is_playing = True

while is_playing:
    secret = random.randint(1, 100)
    tries = 7
    print(bcolors.UNDERLINE + "Välkommen till gissa tal-spelet!")
    print(bcolors.BOLD + "Jag tänker på ett tal mellan 1 och 100. Du har 7 försök!")

    while tries > 0:
        try:
            guess = int(input(bcolors.DEFAULT + "Gissa ett tal: "))
        except ValueError:
            print(bcolors.RED + "Ange ett giltigt heltal, tack.")
            continue

        if guess == secret:
            print(bcolors.GREEN + "Du vann!")
            break
        elif guess > secret:
            print(bcolors.DEFAULT + "Talet är mindre.")
        else:
            print(bcolors.DEFAULT + "Talet är större.")
        
        tries -= 1
        print(bcolors.DEFAULT + f"Du har {tries} försök kvar.\n")

    if tries == 0 and guess != secret:
        print(bcolors.DEFAULT + f"Du förlorade! Det hemliga talet var {secret}.\n")

    again = input(bcolors.DEFAULT + "Vill du spela igen? (j/n): ").strip().lower()

    if again == "j":
        continue  
    elif again == "n":
        is_playing = False
        print(bcolors.DEFAULT + "Tack för att du spelade! ")
    else:
        print(bcolors.RED + "Ogiltigt svar, spelet avslutas.")
        is_playing = False