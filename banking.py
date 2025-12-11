def options():
    print("1-show balance\n 2-withdraw\n 3-deposit \n 4-exit")



def deposit_balance():
    deposit=int(input("enter the amount you want to deposit:"))
    if deposit<0:
        print("invalid")
    else:
        balance += deposit
        print(f" you have successfullly deposited rs {deposit}")
    
def show_balance():
    print(f"your balance amount is={balance}")

def withdraw_balance():
    withdraw=int(input("enter the amount you want to withdraw:"))
    if withdraw>balance:
        print("withdraw not possible:")
    else:
        print(f" the amount withdrawn is {withdraw} ")
        remaining=balance-withdraw
        print(f"the remain anount is {remaining}")
    
balance=0
statement=True
while statement:
    print(options())
  
    choice=input("enter your choice:")

    if choice == '1':
        show_balance()
    elif choice == '2':
        withdraw_balance()
    elif choice == '3':
        deposit_balance()
    elif choice == '4':
        print("we have exited:")
        statement=False

    else:
        print("its not vaid:")

print("thanks for visiting::")












# balance = 0   # global variable

# def options():
#     print("1-show balance\n2-withdraw\n3-deposit\n4-exit")

# def deposit_balance():
#     global balance
#     deposit = int(input("Enter the amount you want to deposit: "))

#     if deposit <= 0:
#         print("Invalid amount!")
#     else:
#         balance += deposit
#         print("You have successfully deposited.")

# def show_balance():
#     print(f"Your balance amount is: {balance}")

# def withdraw_balance():
#     global balance
#     withdraw = int(input("Enter the amount you want to withdraw: "))

#     if withdraw > balance:
#         print("Withdraw not possible.")
#     else:
#         balance -= withdraw
#         print(f"The amount withdrawn is {withdraw}")
#         print(f"The remaining amount is {balance}")

# statement = True

# while statement:
#     options()
#     choice = input("Enter your choice: ")

#     if choice == '1':
#         show_balance()

#     elif choice == '2':
#         withdraw_balance()

#     elif choice == '3':
#         deposit_balance()

#     elif choice == '4':
#         print("We have exited.")
#         statement = False

#     else:
#         print("It's not valid.")

# print("Thanks for visiting.")
