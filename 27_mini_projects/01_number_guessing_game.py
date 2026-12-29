"""Guess the number from 1 to 100 in seven tries."""

import random


def play():
    secret = random.randint(1, 100)
    for attempt in range(1, 8):
        guess = int(input(f"Guess {attempt} of 7: "))
        if guess == secret:
            print(f"Right! You needed {attempt} guesses.")
            return
        print("Too low" if guess < secret else "Too high")
    print("Out of guesses. The number was", secret)


if __name__ == "__main__":
    play()
