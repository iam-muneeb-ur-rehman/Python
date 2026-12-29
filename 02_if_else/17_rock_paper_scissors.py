"""Rock, paper, scissors: decide the winner."""

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def winner(player, computer):
    if player == computer:
        return "draw"
    if BEATS[player] == computer:
        return "player wins"
    return "computer wins"


for hands in (("rock", "scissors"), ("paper", "scissors"), ("rock", "rock")):
    print(*hands, "->", winner(*hands))
