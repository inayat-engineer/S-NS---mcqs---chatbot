# SNS MCQs Quiz Bot (Systems & Network Security)

A simple **Python-based MCQ quiz program** for practicing **Systems & Network Security** topics (attacks, malware, vulnerabilities, prevention, indicators, etc.).  
Questions are loaded from a separate text file, randomized every run, and results are saved in a history file.

---

## Features

- Loads MCQs from `questions.txt`
- **Shuffles options per question** (so the correct answer is not always A/B/C/D)
- Supports choosing **how many questions per round**
- Instant feedback after each question
- Saves attempts to `quiz_history.txt` with date/time and score

---

## Project Structure

- `quiz.py` — main quiz program
- `questions.txt` — MCQ bank (one question per line)
- `quiz_history.txt` — auto-created file that stores your past attempts (after you run the quiz)

---

## Requirements

- Python **3.8+** (recommended)

Check Python:
```bash
python --version
```

---

## How to Run

1. Open terminal in the project folder
2. Run:
```bash
python quiz.py
```

---

## Question File Format (`questions.txt`)

Each line must contain **6 parts** separated by `|`:

1. Question text  
2. Option A  
3. Option B  
4. Option C  
5. Option D  
6. Correct option letter (`A`, `B`, `C`, or `D`)

Example:
```text
What does CIA stand for?|A) Confidentiality, Integrity, Availability|B) Control, Inspection, Authorization|C) Centralization, Integration, Auditing|D) Cryptography, Identity, Authentication|A
```

Notes:
- Do not add extra `|` characters inside options.
- Empty lines are ignored.
- Lines starting with `#` are treated as comments and ignored.

---

## Output / History

After each round, your score is appended to `quiz_history.txt` like:

```
[2026-02-03 21:10:55] Player: Ali | Score: 38/50
```

---

## Common Git Commands (Quick)

Initialize and push to GitHub (first time):
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<OWNER>/<REPO>.git
git push -u origin main
```

---

## Disclaimer

This project is for **educational practice** only.  
Do not use any knowledge gained here for illegal activities.

---

## Author

- GitHub: https://github.com/inayat-engineer