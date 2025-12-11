import random

def roll():
    min_value = 1
    max_value = 6
    roll=random.randint(min_value,max_value)


    return roll

while True:
  players= input("enter the numbers of players : (1-4)")
  if players.isdigit():
    # above checksif its integer5
    players=int(players)
    if 2<=players <=4:
      break
    else: print("no betn 2-4")  
    
  else:
     print("enter valid numbers:")


max_score = 50
players_scores=[0 for _ in range(players)]

while max(players_scores)<max_score:
   for player_idx in range(players):
    print("\nplayer number ",player_idx + 1,"turn has justbeen started: \n")
    current_score = 0

    while True:
      should_roll=input("would you liketo roll:")
      if should_roll.lower()!="yes":
        break
      value =  roll()
      if value == 1:
        print("you rolled  1 turn over:",value)
      else:
        current_score+=value
        print("you rolled",value)

      print("your current score is:",current_score)
    players_scores[player_idx]+=current_score
    print("your total score is:",players_scores[player_idx])
      

