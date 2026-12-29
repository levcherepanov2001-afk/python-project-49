from random import randint

import prompt

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ROUNDS = 3


def is_even(number: int) -> bool:
    return number % 2 == 0


def generate_round() -> tuple[int, str]:
    number = randint(MIN_NUMBER, MAX_NUMBER)
    correct_answer = "yes" if is_even(number) else "no"
    return number, correct_answer


def play() -> None:
    print("Welcome to the Brain Games!")
    user_name = prompt.string("May I have your name? ")
    print(f"Hello, {user_name}!")

    print("Answer \"yes\" if the number is even, otherwise answer \"no\".")

    for _ in range(MAX_ROUNDS):
        number, correct_answer = generate_round()
        print(f"Question: {number}")
        user_answer = prompt.string("Your answer: ", empty=True) or ""

        if user_answer != correct_answer:
            wrong_answer_message = f"'{user_answer}' is the wrong answer ;(. "
            corr_answer_message = f"The correct answer was '{correct_answer}'."
            print(wrong_answer_message + corr_answer_message)
            print(f"Let's try again, {user_name}!")
            return

        print("Correct!")

    print(f"Congratulations, {user_name}!")
