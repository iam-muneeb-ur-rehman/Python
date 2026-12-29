"""Rock, paper, scissors tournament between strategies."""

import random

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
BEATEN_BY = {loser: winner for winner, loser in BEATS.items()}


def always_rock(other_moves):
    return "rock"


def at_random(other_moves):
    return random.choice(list(BEATS))


def beat_last_move(other_moves):
    return BEATEN_BY[other_moves[-1]] if other_moves else "paper"


def play(first, second, rounds=300):
    moves_1, moves_2, wins = [], [], [0, 0]
    for _ in range(rounds):
        a, b = first(moves_2), second(moves_1)
        moves_1.append(a)
        moves_2.append(b)
        wins[0] += BEATS[a] == b
        wins[1] += BEATS[b] == a
    return wins


random.seed(1)
print("always_rock vs beat_last_move:", play(always_rock, beat_last_move))
print("at_random vs beat_last_move:  ", play(at_random, beat_last_move))
