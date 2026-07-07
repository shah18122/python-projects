"""
Classic hand game against the computer, first to three rounds takes the match.
The BEATS table below encodes who defeats whom so scoring stays one lookup.
"""
import random

CHOICES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def play():
    player_score = computer_score = 0
    print("Rock, Paper, Scissors — first to 3 wins! (type 'quit' to exit)\n")

    while player_score < 3 and computer_score < 3:
        player = input("rock / paper / scissors: ").strip().lower()
        if player == "quit":
            return
        if player not in CHOICES:
            print("Invalid choice, try again.")
            continue

        computer = random.choice(CHOICES)
        print(f"Computer chose: {computer}")

        if player == computer:
            print("It's a tie!")
        elif BEATS[player] == computer:
            player_score += 1
            print("You win this round! ✅")
        else:
            computer_score += 1
            print("Computer wins this round ❌")
        print(f"Score — You: {player_score} | Computer: {computer_score}\n")

    print("🎉 You won the game!" if player_score > computer_score else "💻 Computer won the game!")


if __name__ == "__main__":
    play()
