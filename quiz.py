import time

# Quiz Questions Dictionary
quiz = {
    "What is the capital of India?": {
        "a": "Mumbai",
        "b": "Delhi",
        "c": "Kolkata",
        "d": "Chennai",
        "answer": "b"
    },
    "Which language is used for web apps?": {
        "a": "Python",
        "b": "HTML",
        "c": "C++",
        "d": "Java",
        "answer": "b"
    },
    "Who developed Python?": {
        "a": "Dennis Ritchie",
        "b": "James Gosling",
        "c": "Guido van Rossum",
        "d": "Elon Musk",
        "answer": "c"
    },
    "What is 5 + 7?": {
        "a": "10",
        "b": "11",
        "c": "12",
        "d": "13",
        "answer": "c"
    },
    "Which keyword is used for loop in Python?": {
        "a": "for",
        "b": "loop",
        "c": "iterate",
        "d": "repeat",
        "answer": "a"
    }
}

score = 0
total_questions = len(quiz)

print("🔥 Welcome to Python Quiz Game 🔥")
print("You have 10 seconds for each question.\n")

for question, options in quiz.items():
    print(question)
    
    for key in ["a", "b", "c", "d"]:
        print(f"{key}) {options[key]}")
    
    start_time = time.time()
    answer = input("Your answer (a/b/c/d): ").lower()
    end_time = time.time()
    
    time_taken = end_time - start_time
    
    if time_taken > 10:
        print("⏰ Time's up! You took too long.\n")
        continue
    
    if answer == options["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print("❌ Wrong!\n")
    
print("🎯 Quiz Finished!")
print(f"Your Score: {score}/{total_questions}")

percentage = (score / total_questions) * 100
print(f"Percentage: {percentage}%")

if percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")

if percentage >= 40:
    print("🎉 You Passed!")
else:
    print("📚 Better luck next time!")