import random
#import random
#create list
subjects =[
    "srk",
    "messi",
    "kohli",
    "ronaldo",
    "dr abdul kalam",

    "kp oli",
    "prachanda",
    "harry kane"
    ]
actions=[

    "orders",
    "eats",
    "dances",
    "fights",
    "loves",
    "hates",
]

places_or_things=[

    "bikes",
    "nepal",
    "during world war",
    "during ucl",
    "samosa",
    "pizza",
    "balkot",
]

#start the headline generation loop
while True:
    subject = random.choice(subjects)
    action= random.choice(actions)
    placesorthings=random.choice(places_or_things)

    headline=f"BREAKING NEWS : {subject} {action} {placesorthings}"

    print("\n" + headline)
    userinput=input( " \n Do you want another headlines..[yes or no]" ).strip().lower()
    #.strip()......removes extra spces
    if userinput=="no":
        break

print("work done headline made")

