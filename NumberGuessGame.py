import random

number = random.randint(1,10)

while True:
    guess = int(input("Guess the number between 1 to 10 : "))

    if guess>number:
        print("its too high,guess less than this number!")
    elif  guess<number:
        print("its too low, guess high than this number!")
    else:
        print("congrats, your guess is correct!!")
        break








