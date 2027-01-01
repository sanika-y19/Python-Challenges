import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 10.")

secret_number = random.randint(1, 10)

while True:
    guess = int(input("\nTake a guess: "))
    if guess == secret_number:
        print("Congratulations! You guessed the number!")
        break
    else:
        print("Wrong guess. Try again.")