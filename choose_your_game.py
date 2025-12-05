name = input("Enter name: ")
print("Hello, " + name + "! welcome to the game.")

question = input("Do you want to play? (yes/no): ").lower()
if question != "yes":
    print("Maybe next time. Goodbye!")
    quit()

answer = input("you are at a crossroad, do you want to go left or right? ").lower()
if answer == "left":
    answer = input("you have come to a lake, do you want to swim across or wait for a boat? (swim/wait) ").lower()
    if answer == "wait":
        answer = input("you arrive at the island unharmed. there is a house with 3 doors. one red, one yellow and one blue. which colour do you choose? ").lower()
        if answer == "yellow":
            print("you found the treasure! you win!")
        elif answer == "red":
            print("you are burned by fire. game over.")
        elif answer == "blue":
            print("you are eaten by beasts. game over.")
        else:
            print("you chose a door that doesn't exist. game over.")
    else:
        print("you are attacked by trout. game over.")
elif answer == "right":
    print("you fell into a hole. game over.")
    