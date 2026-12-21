import random

numberchoice = random.randint(1,5)

print("You are in a dark room in a mysterious castle.")
print("In front of you are ten doors you must choose one.")
playerChoice = input("choose 1,2,3,4,5,6,7,8,9, or 10:")
playerChoice = playerChoice.strip()
if playerChoice == "1":
    print("you find a room full of treasure. you're rich.")
    print ("GAME OVER,YOU WIN!")
elif playerChoice == "2":
    print("the door opens and a furious ogre hits you with his club.")
    print("GAME OVER, YOU LOSE!")
elif playerChoice == "3":
    print("you go into a room and find a dragon sleeping on a pile of treasure.")
    print("you can either:")
    print("1)try to steal the dragons treasure.")
    print("2) try to tame the dragon.")
    dragonChoice = input("")
    if dragonChoice == "1":
        print("the dragon wakes up and eats you, you are delicious.")
        print("GAME OVER,YOU LOSE!")
    elif dragonChoice == "2":
        print("you tame the dragon and use it to fly out of the castle.")
        print("GAME OVER, YOU WIN!")
    else:
        print("Sorry you didn't enter 1 or 2")
        print("Doing nothing gets you nowhere, you die of starvation.")
        print("GAME OVER, YOU LOSE!")
elif playerChoice == "4":
    print("A knight takes out his sword and strikes you down easily.")
    print("GAME OVER, YOU LOSE!")
elif playerChoice == "5":
    print("A killer bunny jumps at you and bites your head off.")
    print ("GAME OVER, YOU LOSE!")
elif playerChoice == "6":
    print("You walk into a room filled with treasure and skeletons")
    print("You can either")
    print("1)take all the treasure")
    print("2)take only the huge ruby")
    treasureChoice = input("type 1 or 2...: ")
    if treasureChoice == "1":
        print("The ceiling collapses on you")
        print("GAME OVER,YOU LOSE!")
    elif treasureChoice == "2":
        print("The skeletons come to life and help you carry out the rest of the treasure.")
        print ("GAME OVER,YOU WIN!")
    else:
        print("Sorry you didn't enter 1 or 2")
        print("Doing nothing gets you nowhere, you die of starvation.")
        print("GAME OVER, YOU LOSE!")
elif playerChoice == "7":
    print("You walk into a room with a Sphinx")
    print("The Sphinx asks you to answer a riddle")
    print ("I'm thinking of a number from one to five, guess which number I'm thinking of.")
    RiddleChoice = input("")
    if RiddleChoice == numberchoice :
        print("The Sphinx hisses,you guessed correctly.")
        print("She must let you go")
        print("GAME OVER,YOU WIN!")
    else:
        print("You guessed incorrectly hisses the Sphinx")
        print("The Sphinx picks you up and eats you ")
        print("GAME OVER,YOU LOSE!")
elif playerChoice == "8":
    print("You enter a labyrinth and come upon a three way split between hallways labeled.")
    print(":1 left")
    print(":2 forward")
    print(":3 right")
    print(" choose 1, 2, or 3")
    mazechoice = input("")
    if mazechoice == "1":
        print("You hear a creaking noise and look down to see that you stepped on a pressure plate. A volley of arrows flies from the end of the hallway and kills you instantly.")
        print("GAME OVER, YOU LOSE!")
    elif mazechoice == "2":
        print("you find a map and wander according to it for some time, then you realize you were supposed to go right at the beginning.")
        print("when you turn around you hear a growl, a huge creature charges at you impaling you with it's huge horns. ")
        print("GAME OVER, YOU LOSE!")
    elif mazechoice == "3":
        print("You go right and after wandering a little you see a light you run towards it and find a hole broken into the wall you step outside!")
        print("GAME OVER,YOU WIN!")
    else:
        print("Sorry you didn't enter 1, 2 or 3")
        print("Doing nothing gets you nowhere, you die of starvation.")
        print("GAME OVER, YOU LOSE!")
elif playerChoice == "9":
    print("You come into a huge room you can ")
    print("1: go through a thick swamp full of tall twisted trees.")
    print("2: go above the swamp by using the bridge that goes over it.")
    swampchoice_I = input("")
    if swampchoice_I == "1":
        print("1: go with your armour and hope that you don't sink into the ground.")
        print("2: go without your armour and hope you don't encounter any dangers.")
        swampchoice_II = input("")
        if swampchoice_II == "1":
            print("As you walk deeper into the swamp you begin sinking into the mud. you cannot do anything but wait as you drown into the brown darkness of the muddy swamp.  ")
            print("GAME OVER, YOU LOSE!")
        elif swampchoice_II == "2":
            print("You become tired from the loooong walk that you're going on through the swamp you decide to rest on what looks to be a relatively solid patch of land. You never wake up... ")
            print("GAME OVER, YOU LOSE!")
        else:
            print("Sorry you didn't enter 1 or 2")
            print("Doing nothing gets you nowhere, you die of starvation.")
            print("GAME OVER, YOU LOSE!")
    elif swampchoice_I == "2":
        print("You go on the bridge you encounter a terrifying monster blocking the bridge. You can ")
        print("1: tak of your armour try to run past it.")
        print("2: try to fight it")
        swampchoice_III = input("")
        if swampchoice_III == "1":
            print("You run past the monster. As it attacks you it breaks a chunk of the bridge around itself luckily you are already far away from it")
            print("You find an exit at the end of the bridge.")
            print("GAME OVER, YOU WIN!")
        elif swampchoice_III == "2":
            print("The monster wasn't expecting to be attacked and you slice it several times with your sword.")
            print("Then it strikes back and breaks a chunk of the bridge, you fall and get impaled on a particularly sharp branch.")
            print("GAME OVER, YOU LOSE!")
        else:
            print("Sorry you didn't enter 1 or 2")
            print("Doing nothing gets you nowhere, you die of starvation.")
            print("GAME OVER, YOU LOSE!")
    else:
        print("Sorry you didn't enter 1 or 2")
        print("Doing nothing gets you nowhere you die of starvation.")
        print("GAME OVER, YOU LOSE!")
elif playerChoice == "10":
    print("You go to open the door to the room but its stuck, you throw yourself against.")
    print("You stumble into the room still retaining some momentum from your door smash.")
    print("You find out that this room has no floor only after you fall into the hole that makes up the entire room.")
    print("You never hit the bottom and spend the rest of your life falling through the darkness.")
    print("GAME OVER, YOU LOSE!")
else:
    print("A trapdoor opens up beneath you and you fall to your death")
    print("GAME OVER,YOU LOSE!")