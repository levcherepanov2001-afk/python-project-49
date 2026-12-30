from random import randint

MIN_NUMBER = 1
MAX_NUMBER = 100
DESCRIPTION = "Find the greatest common divisor of given numbers."


def find_gcd(first: int, second: int) -> int:
    while second != 0:
        first, second = second, first % second
    return first


def generate_round() -> tuple[str, str]:
    first = randint(MIN_NUMBER, MAX_NUMBER)
    second = randint(MIN_NUMBER, MAX_NUMBER)
    return f"{first} {second}", str(find_gcd(first, second))
