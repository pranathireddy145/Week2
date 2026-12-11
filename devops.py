import random
import time

print("=" * 40)
print("       NUMBER GUESSING GAME")
print("=" * 40)

name = input("Enter your name: ")
score = 0
rounds = 5

print(f"\nWelcome, {name}!")
print("Guess the number between 1 and 100.")

for i in range(1, rounds + 1):
    number = random.randint(1, 100)
    attempts = 0
    print(f"\n--- Round {i} ---")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print("Correct! You won this round!")
                score += max(10 - attempts, 1)
                break

        except ValueError:
            print("Please enter a valid number!")

    print(f"Attempts: {attempts}")
    time.sleep(1)

print("\n" + "=" * 40)
print("          GAME OVER")
print("=" * 40)
print(f"Player: {name}")
print(f"Final Score: {score}")
print("Thanks for playing!")
print("=" * 40)