from config import QUESITON_PATH, ANSWER_PATH


def get_question():
    with open(QUESITON_PATH, "r", encoding="utf-8") as file:
        return file.read()


def save_answer(answer):
    with open(ANSWER_PATH, "w", encoding="utf-8") as file:
        file.write(answer)
