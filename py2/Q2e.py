import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Welcome to the Guessing Game!")
print("I have selected a number between 1 and 100.")
print("Try to guess it!\n")

while True:
    guess = int(input("Enter your guess: "))

    if guess < secret_number:
        print("Too low! Try again.\n")
    elif guess > secret_number:
        print("Too high! Try again.\n")
    else:
        print("🎉 Correct! You guessed the number:", secret_number)
        break

print("\nGame Over. Thanks for playing!")
