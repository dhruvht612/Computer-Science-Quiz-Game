import random
import os

# ---------------- MAIN -----------------
def main():
    while True:
        quiz = Quiz(questions)
        quiz.start()

        # Play again loop with validation
        while True:
            again = input("\nDo you want to play again? (y/n): ").strip().lower()
            if again == "y":
                break
            elif again == "n":
                print("👋 Thanks for playing! Goodbye.")
                return
            else:
                print("❌ Invalid input. Please enter 'y' or 'n'.")

# ---------------- CLASSES -----------------
class Question:
    def __init__(self, question, options, answer, hint, difficulty):
        self.question = question
        self.options = options
        self.answer = answer
        self.hint = hint
        self.difficulty = difficulty

    def ask(self):
        print(f"\n{self.question}")
        for key, value in self.options.items():
            print(f"  {key}: {value}")

        # Give option for hint
        used_hint = False
        while True:
            user_input = input("Your answer (a/b/c/d or 'hint'): ").strip().lower()
            if user_input == "hint":
                print(f"💡 Hint: {self.hint}")
                used_hint = True
            elif user_input in self.options:
                return user_input, used_hint
            else:
                print("❌ Invalid input. Please enter a/b/c/d or 'hint'.")

class Quiz:
    def __init__(self, questions, num_questions=5):
        self.questions = questions
        self.num_questions = num_questions
        self.score = 0

    def start(self):
        print("\n🎓 Welcome to the Computer Science Quiz!")
        print("Scoring: +2 (correct), +1 (correct with hint), -1 (wrong)\n")

        # Ask difficulty
        difficulty = self.choose_difficulty()

        # Filter questions by difficulty
        available = [q for q in self.questions if q.difficulty == difficulty]

        if len(available) < self.num_questions:
            print(f"⚠️ Not enough {difficulty} questions, using all available.")
            selected = available
        else:
            selected = random.sample(available, self.num_questions)

        # Ask questions
        for i, question in enumerate(selected, 1):
            print(f"\nQuestion {i}/{len(selected)}")
            answer, used_hint = question.ask()
            if answer == question.answer:
                if used_hint:
                    print("✅ Correct (used hint)!")
                    self.score += 1
                else:
                    print("✅ Correct!")
                    self.score += 2
            else:
                print(f"❌ Wrong! Correct answer was: {question.answer}")
                self.score -= 1

        print(f"\n🎯 Final Score: {self.score}")
        self.save_score()

    def choose_difficulty(self):
        while True:
            choice = input("Choose difficulty (easy/medium/hard): ").strip().lower()
            if choice in ["easy", "medium", "hard"]:
                return choice
            print("❌ Invalid choice. Please enter easy, medium, or hard.")

    def save_score(self):
        name = input("Enter your name for the leaderboard: ").strip()
        with open("leaderboard.txt", "a") as f:
            f.write(f"{name},{self.score}\n")
        self.show_leaderboard()

    def show_leaderboard(self):
        if not os.path.exists("leaderboard.txt"):
            print("No leaderboard yet.")
            return

        print("\n🏆 Leaderboard:")
        scores = []
        with open("leaderboard.txt", "r") as f:
            for line in f:
                if "," in line:
                    name, score = line.strip().split(",")
                    scores.append((name, int(score)))

        scores.sort(key=lambda x: x[1], reverse=True)
        for i, (name, score) in enumerate(scores[:10], 1):
            print(f"{i}. {name} - {score}")

# ---------------- QUESTIONS -----------------
questions = [
    # Easy
    Question("What does CPU stand for?",
             {"a": "Central Processing Unit", "b": "Computer Personal Unit",
              "c": "Central Peripheral Unit", "d": "Control Process Utility"},
             "a", "It's often called the brain of the computer.", "easy"),

    Question("What does RAM stand for?",
             {"a": "Random Access Memory", "b": "Readily Available Memory",
              "c": "Run Access Module", "d": "Random Allocation Machine"},
             "a", "It is volatile memory used by programs.", "easy"),

    Question("Which of these is an input device?",
             {"a": "Monitor", "b": "Keyboard", "c": "Speaker", "d": "Printer"},
             "b", "It helps you type into the computer.", "easy"),

    Question("What does URL stand for?",
             {"a": "Uniform Resource Locator", "b": "Universal Retrieval Link",
              "c": "Unified Routing List", "d": "User Resource Line"},
             "a", "It's the web address you type in the browser.", "easy"),

    # Medium
    Question("Which data structure uses FIFO (First In, First Out)?",
             {"a": "Stack", "b": "Queue", "c": "Array", "d": "Tree"},
             "b", "Think of people waiting in line.", "medium"),

    Question("Which programming language is mainly used for web browsers?",
             {"a": "Python", "b": "C++", "c": "JavaScript", "d": "Java"},
             "c", "It runs inside your browser.", "medium"),

    Question("Which company developed the Python language?",
             {"a": "Microsoft", "b": "Google", "c": "Guido van Rossum", "d": "Oracle"},
             "c", "It was created by Guido van Rossum in 1991.", "medium"),

    Question("Which OS is open source?",
             {"a": "Windows", "b": "Linux", "c": "macOS", "d": "ChromeOS"},
             "b", "It's popular for servers and developers.", "medium"),

    # Hard
    Question("What is the time complexity of binary search?",
             {"a": "O(n)", "b": "O(log n)", "c": "O(n log n)", "d": "O(1)"},
             "b", "You cut the search space in half each step.", "hard"),

    Question("Which sorting algorithm has the best average complexity?",
             {"a": "Bubble Sort", "b": "Insertion Sort",
              "c": "Merge Sort", "d": "Selection Sort"},
             "c", "Divide and conquer approach.", "hard"),

    Question("What does ACID stand for in databases?",
             {"a": "Atomicity, Consistency, Isolation, Durability",
              "b": "Accuracy, Clarity, Integrity, Dependency",
              "c": "Automatic, Consistent, Indexed, Durable",
              "d": "Array, Class, Instance, Data"},
             "a", "It ensures reliable transactions.", "hard"),

    Question("What does Big-O notation describe?",
             {"a": "Exact runtime of an algorithm",
              "b": "Approximate running time growth",
              "c": "Memory size",
              "d": "Number of processors"},
             "b", "It shows how runtime grows with input size.", "hard"),
]

# Run the program
if __name__ == "__main__":
    main()
