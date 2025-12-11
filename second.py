# rock paper sissor game

import random
gamelist = ["rock","paper","scissor"]
userlist=input("enter your choice=\t")
comp_choice=random.choice(gamelist)

if userlist not in gamelist:
    print("invalid please only enter rock paper or  scissors")

else:
    print(f"user choice is {userlist} and computer choice is {comp_choice}")

if userlist == comp_choice:
    print("item choosen same so match tied")\
    
elif userlist =="rock":
    if comp_choice=="paper":
        print("compuer wins")

    elif comp_choice == "scissor":
        print("you can smell victory")

elif userlist == "paper":
    if comp_choice=="rock":
        print("you win")

    elif comp_choice == "scissor":
        print("you cant smell victory as u lost")


elif userlist == "scissor":
    if comp_choice=="rock":
        print("you lost")

    elif comp_choice == "paper":
        print("you can smell victory as u won")


        
