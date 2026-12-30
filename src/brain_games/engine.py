import prompt

MAX_ROUNDS = 3


def play(game) -> None:
    print("Welcome to the Brain Games!")
    user_name = prompt.string("May I have your name? ")
    print(f"Hello, {user_name}!")

    print(game.DESCRIPTION)

    for _ in range(MAX_ROUNDS):
        question, correct_answer = game.generate_round()
        print(f"Question: {question}")
        user_answer = prompt.string("Your answer: ", empty=True) or ""

        if user_answer != correct_answer:
            wrong_answer_message = f"'{user_answer}' is the wrong answer ;(. "
            corr_answer_message = f"The correct answer was '{correct_answer}'."
            print(wrong_answer_message + corr_answer_message)
            print(f"Let's try again, {user_name}!")
            return

        print("Correct!")

    print(f"Congratulations, {user_name}!")
