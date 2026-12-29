"""Try again a few times before giving up."""

import time

answers = iter([ConnectionError("no answer"), ConnectionError("no answer"), "data received"])


def read_sensor():
    answer = next(answers)
    if isinstance(answer, Exception):
        raise answer
    return answer


for attempt in range(1, 5):
    try:
        print(f"try {attempt}:", read_sensor())
        break
    except ConnectionError as error:
        print(f"try {attempt}: {error}")
        time.sleep(0.05 * 2 ** attempt)  # wait longer every time
else:
    print("giving up")
