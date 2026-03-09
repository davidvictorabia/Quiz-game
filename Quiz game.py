#Quiz_game

questions = (
    "What is the capital of France?: ",
    "What is the largest planet in our solar system?: ",
    "Which element has the chemical symbol 'O'?:",
    "Who painted the Mona Lisa?:",
    "What is the hardest natural substance on Earth?: "
)
options = (
    ("A) Paris", "B) London", "C) Rome", "D) Berlin"),
    ("A) Earth", "B) Jupiter", "C) Mars", "D) Venus"),
    ("A) Oxygen", "B) Hydrogen", "C) Carbon", "D) Nitrogen"),
    ("A) Vincent van Gogh", "B) Pablo Picasso", "C) Leonardo da Vinci", "D) Michelangelo"),
    ("A) Diamond", "B) Gold", "C) Iron", "D)Silver")
)
answers = ("A", "B", "A", "C", "A")
guess = []
score = 0  
num_questions = 0
for question in questions:
    print("-----------------------------")
    print(question)
    for option in options[num_questions]:
        print(option)
    user_guess = input("Enter your answer (A, B, C, or D): ").upper()
    guess.append(user_guess)
    if user_guess == answers[num_questions]:
        score += 1
        print("Correct!")
    else:
        print("Wrong!")
        print(f"The correct answer is: {answers[num_questions]}")
    num_questions += 1

print("-----------------------------")
print("      Quiz Completed!        ")
print("-----------------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guess:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")