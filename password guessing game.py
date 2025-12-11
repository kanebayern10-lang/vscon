#start
import random
easy_words=[
      "varun dhawan",
      "siddharth malhotra",
      "shah rukh khan",
      "Amir khan",
      "salman khan",
      "askhay kumar"

]
medium_words=["rajni kanth","paresh rawal","ajay devgan","amitabh bachanr"]
hard_words=["rajesh khanna","rishi kapoor","dev aanand","akshay kaanna"]

print("welcome ")
print("choose the difficulty level")
level=input("enter the difficulty level::").lower()

if level=="easy":
    secret=random.choice(easy_words)
elif level=="medium":
    secret=random.choice(medium_words)
elif level=="hard":
    secret=random.choice(hard_words)

else:
    print("invalid coice::directly goes to easy ")
    secret=random.choice(easy_words)

attempts = 0
print("\nguess the actor: ")
while True:
    guess=input("enter your guess : ").lower()
    attempts +=1

    if guess == secret:
        print(f"you guessed the correct actor: in {attempts} attempts:")
        break

    else:

        hint = ""
    
    
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    print("hint is:",hint)
      
print("game over")
