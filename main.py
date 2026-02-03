import datetime
import os
import random
import re

QUESTIONS_FILE = "questions.txt"
HISTORY_FILE = "quiz_history.txt"

ANSWER_LETTERS = ["A", "B", "C", "D"]


def _option_text(opt: str) -> str:
    """
    Converts 'A) Something' -> 'Something'
    Keeps text clean for matching after shuffling.
    """
    opt = opt.strip()
    # remove leading like "A) " or "B) "
    return re.sub(r"^[A-Da-d]\)\s*", "", opt).strip()


def load_questions(filename: str):
    """
    File format per line:
    Question?|A) ...|B) ...|C) ...|D) ...|<CorrectLetter>
    """
    questions_list = []

    if not os.path.exists(filename):
        return []

    with open(filename, "r", encoding="utf-8") as file:
        for line_no, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = line.split("|")
            if len(parts) != 6:
                continue

            question = parts[0].strip()
            raw_options = [p.strip() for p in parts[1:5]]
            correct_letter = parts[5].strip().upper()

            if correct_letter not in set(ANSWER_LETTERS):
                continue

            # Find correct option text based on original correct letter
            correct_index = ANSWER_LETTERS.index(correct_letter)
            correct_text = _option_text(raw_options[correct_index])

            # Store options as clean text (without letters)
            options_text = [_option_text(o) for o in raw_options]

            questions_list.append(
                {
                    "question": question,
                    "options_text": options_text,   # e.g., ["AES", "RSA", ...]
                    "correct_text": correct_text,   # e.g., "AES"
                }
            )

    return questions_list


def save_score_to_file(name: str, score: int, total: int, timestamp: str):
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] Player: {name} | Score: {score}/{total}\n")


def ask_question(q: dict) -> bool:
    """
    Shuffles options every time and recalculates the correct letter.
    Returns True if user answered correctly.
    """
    # Pair each option with its text, then shuffle
    opts = list(q["options_text"])
    random.shuffle(opts)

    # Compute new correct letter after shuffle
    correct_index = opts.index(q["correct_text"])
    correct_letter = ANSWER_LETTERS[correct_index]

    print(q["question"])
    for i, opt_text in enumerate(opts):
        letter = ANSWER_LETTERS[i]
        print(f"  {letter}) {opt_text}")

    user_answer = ""
    while user_answer not in set(ANSWER_LETTERS):
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()
        if user_answer not in set(ANSWER_LETTERS):
            print("Quiz Bot: Please type only A, B, C, or D.")

    if user_answer == correct_letter:
        print("Quiz Bot: Correct.\n" + "-" * 45)
        return True
    else:
        print(f"Quiz Bot: Wrong. Correct answer: {correct_letter}) {q['correct_text']}\n" + "-" * 45)
        return False


def start_quiz():
    all_questions = load_questions(QUESTIONS_FILE)

    if not all_questions:
        print(f"Quiz Bot: Oops! I couldn't load the questions. Please check {QUESTIONS_FILE}.")
        return

    print("Quiz Bot: Hello! I am your Systems & Network Security Quiz Bot.")
    user_name = input("Quiz Bot: First, may I know your name? ").strip() or "Student"
    print(f"\nQuiz Bot: Welcome, {user_name}!\n")

    while True:
        try:
            n = input("Quiz Bot: How many questions this round? (e.g., 25/50/100, Enter=50): ").strip()
            questions_per_round = 50 if n == "" else int(n)
        except ValueError:
            questions_per_round = 50

        questions_per_round = max(1, min(questions_per_round, len(all_questions)))
        round_questions = random.sample(all_questions, k=questions_per_round)

        score = 0
        for i, q in enumerate(round_questions, start=1):
            print(f"Quiz Bot: Question {i}/{questions_per_round}")
            if ask_question(q):
                score += 1

        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\nQuiz Bot: Finished, {user_name}!")
        print(f"Quiz Bot: Attempt Date & Time: {current_time}")
        print(f"Quiz Bot: Score: {score}/{questions_per_round} ({(score/questions_per_round)*100:.1f}%)")

        save_score_to_file(user_name, score, questions_per_round, current_time)
        print(f"Quiz Bot: Saved to {HISTORY_FILE}.")

        choice = input("\nQuiz Bot: Play another round? (yes/no): ").strip().lower()
        if choice != "yes":
            print(f"Quiz Bot: Allah Hafiz, {user_name}!")
            break
        print()


if __name__ == "__main__":
    start_quiz()