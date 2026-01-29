num = int(input("Enter a number: "))

if num//2==0:
    print(num,"is Even Number !")
else:
    print(num,"is odd Number!")

import random

def roll_dice():
    # Generates a random number between 1 and 6
    result = random.randint(1, 6)
    return result

# Simulate rolling a die
print("You rolled a:", roll_dice())


import random

result=random.choice(["head","tails"])

if random.randint(0,1)==0:
    print("heads")
else:
    print("tails")









