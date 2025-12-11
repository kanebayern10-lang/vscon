# import random
# import time

# def spinrow():
#     symbols=['😊', '😂', '❤️',' 🙌']
#     ans=[ random.choice(symbols) for symbol in range(3)]

# def printrow(spin):
#     print("--" .join(spin))
# def getpay(spin,bet):
#     if spin[1] == spin[2]==spin[3]=='😂':
#         print("you won")
#         bet=bet*2
#         return bet
#     elif spin[1] == spin[2]==spin[3]=='❤️':
#         print("you won")
#         bet=bet*100
#         return bet
#     elif spin[1] == spin[2]==spin[3]=='🙌':
#         print("you won")
#         bet=bet*10
#         return bet
#     elif spin[1] == spin[2]==spin[3]=='😊':
#         print("you won")
#         bet=bet*50
#         return bet
#     else:
#         print("sorry u won nothing")
#         return 0
    
    

    

# def main():
#     balance=150
#     print("-------------------")
#     print("welcome:")
#     print("symbols: 😊😂❤️🙌")

#     while balance > 0:
#         print(f"current balance {balance}")
#         bet=int(input("enter your bet amount "))
#         if bet.isdigit():
#             print("you aregonna bet")
#             continue
#         else:
#             print("man enter your amount :")

#         bet=int(bet)
#         if bet<0:print("invalid") 
#         else:
#             continue
#         balance -= bet

#         spin=spinrow()
#         print(" time.sleep(3) \n spinning...")
#         printrow(spin)

#         wonamount= getpay(spin,bet)
#         if wonamount > 0:
#             print(f"you won {wonamount}")
#         else:
#             print("try next time")
        
#         playagain=input("uwanna play agin:")
#         if playagain !='y':
#             break
#         else:
#             continue
#     print(f"BALANCE IS {balance}")
        



# if __name__=='__main__':
#     main()
import random
import time

def spinrow():
    symbols = ['😊', '😂', '❤️', '🙌']
    return [random.choice(symbols) for _ in range(3)]

def printrow(spin):
    print("--".join(spin))

def getpay(spin, bet):
    # all three match
    if spin[0] == spin[1] == spin[2] == '😂':
        print("Jackpot 😂! You won!")
        return bet * 2
    elif spin[0] == spin[1] == spin[2] == '❤️':
        print("Mega win ❤️! You won!")
        return bet * 100
    elif spin[0] == spin[1] == spin[2] == '🙌':
        print("Good win 🙌! You won!")
        return bet * 10
    elif spin[0] == spin[1] == spin[2] == '😊':
        print("Nice win 😊! You won!")
        return bet * 50
    else:
        print("Sorry, you won nothing.")
        return 0

def main():
    balance = 150
    print("-------------------")
    print("WELCOME")
    print("Symbols: 😊 😂 ❤️ 🙌")
    print("-------------------")

    while balance > 0:
        print(f"Current balance: {balance}")

        bet_input = input("Enter your bet amount: ")

        # Check valid bet input
        if not bet_input.isdigit():
            print("Invalid input! Enter a number.")
            continue

        bet = int(bet_input)

        if bet <= 0:
            print("Bet must be greater than zero.")
            continue

        if bet > balance:
            print("You don't have enough balance.")
            continue

        balance -= bet

        print("Spinning...")
        time.sleep(2)

        spin = spinrow()
        printrow(spin)

        wonamount = getpay(spin, bet)
        balance += wonamount

        if wonamount > 0:
            print(f"You won: {wonamount}")

        playagain = input("Do you want to play again? (y/n): ")
        if playagain.lower() != 'y':
            break

    print(f"Final Balance: {balance}")
    print("Thank you for playing!")

if __name__ == "__main__":
    main()
