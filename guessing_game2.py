import random

secret = random.randint(1, 100)
tries = 0

while tries < 5:
    guess = int(input("Guess a number from 1 to 100: "))
    tries += 1
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("Correct! It took you", tries, "tries.")
        break
else:
    print("Out of tries! The secret number was", secret)
