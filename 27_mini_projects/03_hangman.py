"""Hangman, with the guesses given in advance."""


def play(word, guesses, lives=6):
    shown = set()
    for letter in guesses:
        if letter in word:
            shown.add(letter)
        else:
            lives -= 1
        view = " ".join(ch if ch in shown else "_" for ch in word)
        print(f"{letter}: {view}   lives: {lives}")
        if "_" not in view:
            return "You won!"
        if lives == 0:
            return f"You lost, the word was {word}."
    return "Not finished yet."


print(play("antenna", guesses="esatn"))
