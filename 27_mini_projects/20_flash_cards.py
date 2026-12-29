"""Flash cards that come back later the better you know them."""

from datetime import date, timedelta

GAPS = [1, 3, 7, 14, 30]  # days until the next review


class Card:
    def __init__(self, question, answer, today):
        self.question, self.answer = question, answer
        self.level, self.due = 0, today

    def review(self, correct, today):
        self.level = min(self.level + 1, len(GAPS) - 1) if correct else 0
        self.due = today + timedelta(days=GAPS[self.level])


card = Card("What does len([1, 2]) return?", "2", today=date(2026, 12, 29))
for correct in (True, True, False, True):
    today = card.due
    card.review(correct, today)
    print(today, "right" if correct else "wrong", "-> next review", card.due)
