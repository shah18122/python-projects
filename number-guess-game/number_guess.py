"""
A tiny terminal game: the computer picks a number and you try to find it,
getting a 'higher' or 'lower' nudge after every guess.
"""
import random


def play():
    low, high = 1, 100
    secret = random.randint(low, high)
    attempts = 0
    print(f"I'm thinking of a number between {low} and {high}. Can you guess it?")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1
        if guess < secret:
            print("Too low! Try higher.")
        elif guess > secret:
            print("Too high! Try lower.")
        else:
            print(f"🎉 Correct! You got it in {attempts} attempts.")
            break


if __name__ == "__main__":
    play()
    while input("Play again? (y/n): ").strip().lower() == "y":
        play()
