import random

print("=== Guess the Number ===")

name = input("Enter your name: ")
print("Hello", name)

number = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Guess (1-10): "))
    attempts += 1

    if guess == number:
        print("Correct! You win")
        print("Attempts:", attempts)
        break
    elif guess > number:
        print("Too high!")
    else:
        print("Too low!")
