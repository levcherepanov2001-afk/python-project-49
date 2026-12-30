from random import choice, randint

MIN_NUMBER = 1
MAX_NUMBER = 100
DESCRIPTION = "What is the result of the expression?"
OPERATORS = ("+", "-", "*")


def calculate(first: int, second: int, operator: str) -> int:
    match operator:
        case "+":
            return first + second
        case "-":
            return first - second
        case "*":
            return first * second
        case _:
            raise ValueError(f"Unsupported operator: {operator}")


def generate_round() -> tuple[str, str]:
    first = randint(MIN_NUMBER, MAX_NUMBER)
    second = randint(MIN_NUMBER, MAX_NUMBER)
    operator = choice(OPERATORS)

    return f"{first} {operator} {second}", str(calculate(first, second, operator))
