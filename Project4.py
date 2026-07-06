# -- GENERAL KNOWLEDGE QUIZ --

score = 0

questions = [
    {
        "question": "What is the capital of France?",
        "answer": "paris"
    },
    {
        "question": "How many continents are on Earth?",
        "answer": "7"
    },
    {
        "question": "What is the chemical symbol for water?",
        "answer": "h2o"
    },
    {
        "question": "Who wrote Romeo and Juliet?",
        "answer": "shakespeare"
    },
    {
        "question": "What planet is closest to the Sun?",
        "answer": "mercury"
    },
]

print("=== General Knowledge Quiz ===")
print(f"Answer {len(questions)} questions. Good luck!\n")

for i, q in enumerate(questions):
    # enumerate() gives us both the index (i) and the item (q) at the same time
    # i starts at 0, so we do i+1 to show question numbers starting from 1
    print(f"Q{i + 1}: {q['question']}")
    user_answer = input("Your answer: ").strip().lower()
    # .strip() removes accidental spaces. .lower() makes it case-insensitive
    # so "Paris", "paris", "PARIS" all count as correct

    if user_answer == q['answer']:
        print("Correct!\n")
        score = score + 1   # accumulator — same pattern as the expense tracker
    else:
        print(f"Wrong! The answer is: {q['answer'].capitalize()}\n")

# Final score
print("=" * 30)
print(f"Quiz over! You scored {score} out of {len(questions)}.")

if score == len(questions):
    print("Perfect score! Outstanding!")
elif score >= len(questions) // 2:
    print("Good effort! Keep studying.")
else:
    print("Keep practising, you'll get there!")
print("=" * 30)