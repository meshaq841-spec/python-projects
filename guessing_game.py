import random

secret = random.randint(1, 10)
guess = 0
tries = 0

while guess != secret:
    guess = int(input("Guess a number between 1 and 10: "))
    tries = tries + 1
    if guess < secret:
        print("Bigger")
    elif guess > secret:
        print("Smaller")

print("You win!")
print("Tries:", tries)
