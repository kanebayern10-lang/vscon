import turtle
import time
WIDTH,HEIGHT = 500,500
import random
colors=['red','blue','green','black','purple']



def noofturtles():
    racers=0
    while True:
        racers=input("enter the no of racers: (2-10):")
        if racers.isdigit():
            racers=int(racers)
        else:
            print("input is  not valid")
            continue
        if 2<=racers<=10:
            return racers
        else:
            print("input is  not valid:no neededbetn 2-10:")
            continue
def create_turtles(colors):
    turtles =[]
    spacingx=WIDTH // (len(colors)+1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i+1)*spacingx, -HEIGHT//2 + 20)
        racer.pendown()

        turtles.append(racer)
    return turtles


def race(colors):
    turtles=create_turtles(colors)
    while True:
        for racer in turtles:
            distance=random.randrange(1,30)
            racer.forward(distance)

            y=racer.pos()
            if y >= HEIGHT / 2-10:
                return colors[turtle.index(racer)]
            

def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title("shuvam  can do it")

racers=noofturtles()
init_turtle()

# racer = turtle.Turtle()
# racer.speed(2)
# racer.penup()

# racer.forward(100)
# racer.left(30)
# racer.backward(60)
# racer.shape('turtle')
# racer.color('orange')

# time.sleep(20)
random.shuffle(colors)
colors = colors[:racers]
# create_turtles(colors)

winner = race(colors)
print(winner)

        