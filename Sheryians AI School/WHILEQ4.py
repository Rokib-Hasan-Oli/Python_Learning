# Create a random number guessing game with python.

import random
num = guess = failtime = Check = 0
while Check == 0:
    failtime+=1
    num = random.randint(1,10)
    guess = int (input("Enter the Number between 1 to 10 : "))
    if num ==guess:
        print(f"You win. total try: {failtime}")
        Check=1
    else:
        print(f"You fail. total try: {failtime}")
