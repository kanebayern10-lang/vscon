import random
import time

OPERATORS = ["+", "-", "*"]
MIN = 1
MAX = 15
TOTAL_PROBLEMS = 5

def problems():
    left = random.randint(MIN, MAX)
    right = random.randint(MIN, MAX)
    operator = random.choice(OPERATORS)  # FIXED
    exp = f"{left} {operator} {right}"
    answer = eval(exp)
    return exp, answer

wrong = 0

input("Press Enter to start...")
print("---")

start_time = time.time()

for i in range(TOTAL_PROBLEMS):
    exp, answer = problems()
    while True:
        guess = input(f"Problem {i+1}: {exp} = ")
        try:
            if int(guess) == answer:
                break
            else:
                print("Incorrect. Try again.")
                wrong += 1
        except ValueError:
            print("Please enter a valid number.")

end_time = time.time()
total_time = round(end_time - start_time, 2)
print(f"You completed the quiz in {total_time} seconds with {wrong} wrong attempt(s).")

