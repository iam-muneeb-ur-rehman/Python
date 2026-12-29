"""A quiz that keeps score."""

QUESTIONS = {
    "Capital of Pakistan?": "islamabad",
    "What is 2 ** 5?": "32",
    "Which keyword defines a function?": "def",
}


def run_quiz():
    score = 0
    for question, answer in QUESTIONS.items():
        if input(question + " ").strip().lower() == answer:
            print("Correct!")
            score += 1
        else:
            print("The answer is", answer)
    print(f"Score: {score}/{len(QUESTIONS)}")


if __name__ == "__main__":
    run_quiz()
