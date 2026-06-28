# project 1

# SNAKE, WATER, GUN GAME

import random

def game(userinput, compinput):
    if (userinput == compinput):
        print("tie between both")
        # below this one cam make use of else statement and then incude all below elif statements in it easily
    elif (userinput == "snake" and compinput=="water"):
        print("userinput wins")
    elif (userinput == "water" and compinput=="snake"):
        print("compinput wins")
    elif (userinput == "water" and compinput=="gun"):
        print("userinput wins")
    elif (userinput == "gun" and compinput=="water"):
        print("compinput wins")
    elif (userinput == "gun" and compinput=="snake"):
        print("userinput wins")
    elif (userinput == "snake" and compinput=="gun"):
        print("compinput wins")
    else :
        print ("invalid input")
def main():
    userinput = input("Enter snake or water or gun: ")
    choices=["snake", "water", "gun"]
    # here one can use dictionary to assign key as snake, water fun and value corresponds to 1, -1,0 in a way that makes easy to write code statements, but writing full words will also be good as the one using the code can know what is being done in better way
    compinput = random.choice(choices)
    print("userinput", userinput , "compinput", compinput)
    (game(userinput, compinput))

if __name__ == "__main__":
    main()