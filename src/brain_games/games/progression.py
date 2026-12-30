from random import randint

DESCRIPTION = "What number is missing in the progression?"
LENGTH = 10
MAX_START = 20
MAX_STEP = 10


def build_progression(start: int, step: int, length: int) -> list[str]:
    numbers = []
    for index in range(length):
        numbers.append(str(start + index * step))
    return numbers


def generate_round() -> tuple[str, str]:
    start = randint(1, MAX_START)
    step = randint(1, MAX_STEP)
    hidden = randint(0, LENGTH - 1)
    numbers = build_progression(start, step, LENGTH)
    answer = numbers[hidden]
    numbers[hidden] = ".."
    return " ".join(numbers), answer
