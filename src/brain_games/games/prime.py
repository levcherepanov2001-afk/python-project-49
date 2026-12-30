from random import randint

MIN_NUMBER = 1
MAX_NUMBER = 100
DESCRIPTION = 'Answer "yes" if given number is prime. Otherwise answer "no".'


def is_prime(number: int) -> bool:
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def generate_round() -> tuple[str, str]:
    number = randint(MIN_NUMBER, MAX_NUMBER)
    return str(number), "yes" if is_prime(number) else "no"
