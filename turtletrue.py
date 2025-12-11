import turtle
import time
import random

WIDTH, HEIGHT = 500, 500
colors = ['red', 'blue', 'green', 'black', 'purple', 'orange', 'yellow', 'brown', 'cyan', 'pink']

def noofturtles():
    while True:
        racers = input("Enter the number of racers (2-10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("Input is not valid. Please enter a number.")
            continue
        if 2 <= racers <= 10:
            return racers
        else:
            print("Number must be between 2 and 10.")

def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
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
    turtles = create_turtles(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1, 20)
            racer.forward(distance)
            x, y = racer.pos()
            if y >= HEIGHT//2 - 10:
                return racer.color()[0]  # Return the winning turtle's color

def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Shuvam's Turtle Race")

# Main program
racers = noofturtles()
init_turtle()

random.shuffle(colors)
selected_colors = colors[:racers]

winner = race(selected_colors)
print(f"The winner is: {winner}")

time.sleep(5)
