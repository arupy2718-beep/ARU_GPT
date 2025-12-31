import random

# Questions format: (question, answer)
questions = [
    ("What is 2 + 2?", "4"),
    ("Color of the sky?", "blue"),
    ("Days in a week?", "7"),
    ("What is 5 - 3?", "2"),
    ("Which animal says 'meow'?", "cat")
]

score = 0
current = None  # current question

def play_quiz(answer=None):
    global score, current

    # Start new quiz
    if answer is None:
        current = random.choice(questions)
        return f"🎮 Quiz Time! ⭐\n{current[0]}"

    # If quiz not started yet
    if current is None:
        return "⚠️ Please start the quiz first by typing 'play quiz' 🎮"

    # Check answer
    if answer.lower() == current[1].lower():
        score += 1
        response = f"🎉 Correct! ⭐ Score: {score}"
    else:
        response = f"❌ Wrong! Correct is {current[1]} ⭐ Score: {score}"

    current = None  # reset for next question
    return response
