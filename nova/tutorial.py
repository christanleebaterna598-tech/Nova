"""Interactive beginner tutorial for NOVA."""

LESSONS = [
    ("Lesson 1 — Your first output",
     "The show command displays something on the screen.",
     'show#"Hello, world!"#',
     "You used show#...# to print your first message."),
    ("Lesson 2 — Variables",
     "A variable stores a value so you can use it later.",
     'let#player#="NOVA"#\nshow#player#',
     "The value NOVA was saved in a variable named player."),
    ("Lesson 3 — Ask the user",
     "The ask command waits for the user to type an answer.",
     "ask#name#\nshow#name#",
     "The answer is stored in the name variable."),
    ("Lesson 4 — Math",
     "NOVA can add and subtract numbers.",
     "add#5#to#10#\nsubtract#10#from#3#",
     "The results are 15 and -7."),
    ("Lesson 5 — Random numbers",
     "Generate a random whole number between two limits.",
     "random#1#to#100#",
     "NOVA chooses a number from 1 through 100."),
    ("Lesson 6 — Your mini program",
     "Put commands together to make a tiny program.",
     'let#game#="NOVA Quest"#\nshow#"Welcome to " + game#\nshow#"Good luck!"#',
     "Great work! You combined variables and output."),
]


def run_tutorial() -> None:
    print("\n================================")
    print("       WELCOME TO NOVA ACADEMY")
    print("================================")
    print("A short, interactive introduction to NOVA.\n")
    for title, explanation, code, summary in LESSONS:
        print(f"\n{title}")
        print(explanation)
        print("\nExample:")
        for code_line in code.splitlines():
            print(f"  {code_line}")
        try:
            input("\nPress Enter when you're ready for the next lesson...")
        except (EOFError, KeyboardInterrupt):
            print("\nTutorial paused. Restart it with tutorial#.")
            return
        print(summary)
    print("\nYou completed NOVA Academy. Nice work!")
    print("Try running your own .nova file next.\n")
