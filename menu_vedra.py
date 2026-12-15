"""
ITCS102: Fundamentals of Computer Programming
Final Project: Python Fundamentals - Interactive Menu Program

Topics: Print Statements, Variables, Operators, Conditionals,
        Loops, Lists, Functions, and Run Your Own Program.

How to run:  python menu_surname.py
"""


# ----------------------------------------------------------------------
# HELPER FUNCTIONS
# ----------------------------------------------------------------------
def line(char="=", width=60):
    """Print a decorative line."""
    print(char * width)


def header(title):
    """Print a nice title banner."""
    print()
    line()
    print(title.center(60))
    line()


def pause():
    """Wait for the user before continuing."""
    input("\nPress Enter to continue...")


def get_choice(prompt, valid_options):
    """Keep asking until the user types a valid option (error handling)."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_options:
            return choice
        print(f"  [!] Invalid choice '{choice}'. "
              f"Please pick one of: {', '.join(valid_options)}")


def show_and_run(title, explanation, code):
    """Show the explanation, display the example code, then run it."""
    header(title)
    print(explanation)
    print("\n--- CODE ---")
    print(code.strip())
    print("\n--- OUTPUT ---")
    try:
        exec(code, {})
    except Exception as error:
        print(f"[!] Error while running example: {error}")
    pause()


# ----------------------------------------------------------------------
# TOPIC 1: PRINT STATEMENTS
# ----------------------------------------------------------------------
def print_menu():
    while True:
        header("TOPIC 1: PRINT STATEMENTS")
        print("[1] Basic print()")
        print("[2] Printing multiple values (sep and end)")
        print("[3] f-strings (formatted output)")
        print("[4] Escape characters (\\n, \\t)")
        print("[5] Back to Main Menu")
        choice = get_choice("Choose (1-5): ", ["1", "2", "3", "4", "5"])

        if choice == "1":
            show_and_run(
                "Basic print()",
                "print() displays text or values on the screen.",
                '''
print("Hello, World!")
print("Welcome to Python programming")
print(2024)
''')
        elif choice == "2":
            show_and_run(
                "sep and end",
                "sep changes the separator between values; "
                "end changes what is printed at the end (default is a new line).",
                '''
print("Python", "is", "fun", sep="-")
print("Loading", end="...")
print("Done!")
''')
        elif choice == "3":
            show_and_run(
                "f-strings",
                "An f-string lets you place variables inside text using { }.",
                '''
name = "Juan"
age = 19
print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.")
''')
        elif choice == "4":
            show_and_run(
                "Escape Characters",
                "\\n makes a new line, \\t makes a tab space.",
                '''
print("Line 1\\nLine 2\\nLine 3")
print("Name:\\tJuan")
print("Course:\\tBSIT")
''')
        else:
            return


# ----------------------------------------------------------------------
# TOPIC 2: VARIABLES
# ----------------------------------------------------------------------
def variables_menu():
    while True:
        header("TOPIC 2: VARIABLES")
        print("[1] Creating variables")
        print("[2] Data types")
        print("[3] Type conversion (casting)")
        print("[4] User input")
        print("[5] Back to Main Menu")
        choice = get_choice("Choose (1-5): ", ["1", "2", "3", "4", "5"])

        if choice == "1":
            show_and_run(
                "Creating Variables",
                "A variable is a name that stores a value. "
                "Python does not need you to declare its type.",
                '''
student_name = "Maria"
grade = 92.5
is_passed = True
print(student_name)
print(grade)
print(is_passed)

x = y = z = 10          # same value for many variables
a, b = 1, 2             # many values at once
print(x, y, z, a, b)
''')
        elif choice == "2":
            show_and_run(
                "Data Types",
                "Common types: int, float, str, bool. "
                "Use type() to check the type of a value.",
                '''
print(type(10))          # int   - whole number
print(type(3.14))        # float - decimal number
print(type("Python"))    # str   - text
print(type(True))        # bool  - True or False
''')
        elif choice == "3":
            show_and_run(
                "Type Conversion",
                "int(), float(), and str() convert a value to another type.",
                '''
number_text = "25"
number = int(number_text)
print(number + 5)            # 30 (math works after converting)

print(float(7))              # 7.0
print("Age: " + str(19))     # convert number to text
''')
        else:
            if choice == "4":
                header("User Input")
                print("input() asks the user to type something. "
                      "It always returns text (str).\n")
                print("--- CODE ---")
                print('name = input("Enter your name: ")\n'
                      'age = int(input("Enter your age: "))\n'
                      'print(f"Hello {name}, next year you will be {age + 1}.")')
                print("\n--- TRY IT ---")
                name = input("Enter your name: ")
                try:
                    age = int(input("Enter your age: "))
                    print(f"Hello {name}, next year you will be {age + 1}.")
                except ValueError:
                    print("[!] Age must be a whole number.")
                pause()
            else:
                return


# ----------------------------------------------------------------------
# TOPIC 3: OPERATORS
# ----------------------------------------------------------------------
def operators_menu():
    while True:
        header("TOPIC 3: OPERATORS")
        print("[1] Arithmetic operators")
        print("[2] Comparison operators")
        print("[3] Logical operators")
        print("[4] Assignment operators")
        print("[5] Mini Calculator (try it!)")
        print("[6] Back to Main Menu")
        choice = get_choice("Choose (1-6): ", ["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            show_and_run(
                "Arithmetic Operators",
                "+  -  *  /  //(floor division)  %(remainder)  **(power)",
                '''
a, b = 17, 5
print("Add:", a + b)
print("Subtract:", a - b)
print("Multiply:", a * b)
print("Divide:", a / b)
print("Floor Divide:", a // b)
print("Modulus:", a % b)
print("Power:", a ** 2)
''')
        elif choice == "2":
            show_and_run(
                "Comparison Operators",
                "They compare two values and give True or False.",
                '''
x, y = 10, 20
print(x == y)   # equal to
print(x != y)   # not equal to
print(x < y)    # less than
print(x > y)    # greater than
print(x <= 10)  # less than or equal
print(y >= 30)  # greater than or equal
''')
        elif choice == "3":
            show_and_run(
                "Logical Operators",
                "and -> both must be True | or -> at least one True | "
                "not -> reverses the result.",
                '''
age = 20
has_id = True
print(age >= 18 and has_id)    # True
print(age < 18 or has_id)      # True
print(not has_id)              # False
''')
        elif choice == "4":
            show_and_run(
                "Assignment Operators",
                "They store or update a value in a variable.",
                '''
score = 10
score += 5     # score = score + 5
print(score)
score -= 3     # score = score - 3
print(score)
score *= 2     # score = score * 2
print(score)
score //= 4    # score = score // 4
print(score)
''')
        elif choice == "5":
            header("Mini Calculator")
            try:
                num1 = float(input("First number : "))
                op = get_choice("Operator (+ - * / // % **): ",
                                ["+", "-", "*", "/", "//", "%", "**"])
                num2 = float(input("Second number: "))
                if op == "+":
                    result = num1 + num2
                elif op == "-":
                    result = num1 - num2
                elif op == "*":
                    result = num1 * num2
                elif op == "/":
                    result = num1 / num2
                elif op == "//":
                    result = num1 // num2
                elif op == "%":
                    result = num1 % num2
                else:
                    result = num1 ** num2
                print(f"Result: {num1} {op} {num2} = {result}")
            except ValueError:
                print("[!] Please enter valid numbers.")
            except ZeroDivisionError:
                print("[!] You cannot divide by zero.")
            pause()
        else:
            return


# ----------------------------------------------------------------------
# TOPIC 4: CONDITIONALS
# ----------------------------------------------------------------------
def conditionals_menu():
    while True:
        header("TOPIC 4: CONDITIONALS")
        print("[1] if statement")
        print("[2] if - else")
        print("[3] if - elif - else")
        print("[4] Grade checker (try it!)")
        print("[5] Back to Main Menu")
        choice = get_choice("Choose (1-5): ", ["1", "2", "3", "4", "5"])

        if choice == "1":
            show_and_run(
                "if Statement",
                "The code inside 'if' runs only when the condition is True.",
                '''
temperature = 35
if temperature > 30:
    print("It's a hot day! Drink water.")
print("End of program")
''')
        elif choice == "2":
            show_and_run(
                "if - else",
                "'else' runs when the condition is False.",
                '''
age = 16
if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")
''')
        elif choice == "3":
            show_and_run(
                "if - elif - else",
                "Use 'elif' to check many conditions in order.",
                '''
number = 0
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
''')
        elif choice == "4":
            header("Grade Checker")
            try:
                grade = float(input("Enter your grade (0-100): "))
                if grade < 0 or grade > 100:
                    print("[!] Grade must be between 0 and 100.")
                elif grade >= 90:
                    print("Excellent! (A)")
                elif grade >= 80:
                    print("Very Good! (B)")
                elif grade >= 75:
                    print("Passed! (C)")
                else:
                    print("Failed. Study harder! (F)")
            except ValueError:
                print("[!] Please enter a number.")
            pause()
        else:
            return


# ----------------------------------------------------------------------
# TOPIC 5: LOOPS
# ----------------------------------------------------------------------
def loops_menu():
    while True:
        header("TOPIC 5: LOOPS")
        print("[1] for loop")
        print("[2] while loop")
        print("[3] break and continue")
        print("[4] Nested loops (multiplication table)")
        print("[5] Back to Main Menu")
        choice = get_choice("Choose (1-5): ", ["1", "2", "3", "4", "5"])

        if choice == "1":
            show_and_run(
                "for Loop",
                "A for loop repeats code a set number of times "
                "or goes through every item of a sequence.",
                '''
for i in range(1, 6):
    print("Count:", i)

for letter in "PYTHON":
    print(letter, end=" ")
print()
''')
        elif choice == "2":
            show_and_run(
                "while Loop",
                "A while loop repeats as long as its condition is True.",
                '''
countdown = 5
while countdown > 0:
    print(countdown)
    countdown -= 1
print("Blast off!")
''')
        elif choice == "3":
            show_and_run(
                "break and continue",
                "break stops the loop completely; "
                "continue skips to the next round.",
                '''
for n in range(1, 11):
    if n == 3:
        continue        # skip 3
    if n == 8:
        break           # stop at 8
    print(n, end=" ")
print()
''')
        elif choice == "4":
            show_and_run(
                "Nested Loops",
                "A loop inside another loop. Here is a 5x5 multiplication table.",
                '''
for row in range(1, 6):
    for col in range(1, 6):
        print(f"{row * col:3}", end=" ")
    print()
''')
        else:
            return


# ----------------------------------------------------------------------
# TOPIC 6: LISTS
# ----------------------------------------------------------------------
def lists_menu():
    while True:
        header("TOPIC 6: LISTS")
        print("[1] Creating and accessing lists")
        print("[2] Adding and removing items")
        print("[3] Slicing and looping")
        print("[4] Useful list functions")
        print("[5] Sorting")
        print("[6] Back to Main Menu")
        choice = get_choice("Choose (1-6): ", ["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            show_and_run(
                "Creating Lists",
                "A list stores many values in one variable. "
                "Index starts at 0. Negative index counts from the end.",
                '''
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])     # first item
print(fruits[-1])    # last item
fruits[1] = "mango"  # change an item
print(fruits)
''')
        elif choice == "2":
            show_and_run(
                "Add and Remove",
                "append() adds to the end, insert() adds at a position, "
                "remove() deletes by value, pop() deletes by index.",
                '''
colors = ["red", "green"]
colors.append("blue")
colors.insert(1, "yellow")
print(colors)
colors.remove("green")
print(colors)
removed = colors.pop()
print("Removed:", removed)
print(colors)
''')
        elif choice == "3":
            show_and_run(
                "Slicing and Looping",
                "list[start:stop] gets part of a list (stop is not included).",
                '''
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])    # [20, 30, 40]
print(numbers[:3])     # [10, 20, 30]
print(numbers[::-1])   # reversed

for n in numbers:
    print(n * 2, end=" ")
print()
''')
        elif choice == "4":
            show_and_run(
                "Useful Functions",
                "len(), sum(), min(), max(), count(), and 'in' are very handy.",
                '''
scores = [85, 90, 78, 92, 90]
print("Length :", len(scores))
print("Sum    :", sum(scores))
print("Average:", sum(scores) / len(scores))
print("Highest:", max(scores))
print("Lowest :", min(scores))
print("90 appears", scores.count(90), "times")
print("Is 78 in list?", 78 in scores)
''')
        elif choice == "5":
            show_and_run(
                "Sorting",
                "sort() changes the list itself; sorted() makes a new sorted list.",
                '''
names = ["Zed", "Anna", "Mark", "Ben"]
print(sorted(names))
names.sort(reverse=True)
print(names)
''')
        else:
            return


# ----------------------------------------------------------------------
# TOPIC 7: FUNCTIONS
# ----------------------------------------------------------------------
def functions_menu():
    while True:
        header("TOPIC 7: FUNCTIONS")
        print("[1] Defining and calling a function")
        print("[2] Parameters and return values")
        print("[3] Default parameters")
        print("[4] Functions with lists")
        print("[5] Recursion (factorial)")
        print("[6] Back to Main Menu")
        choice = get_choice("Choose (1-6): ", ["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            show_and_run(
                "Defining Functions",
                "A function is a reusable block of code. "
                "Use 'def' to create it and its name to call it.",
                '''
def greet():
    print("Hello from a function!")

greet()
greet()    # can be called many times
''')
        elif choice == "2":
            show_and_run(
                "Parameters and Return",
                "Parameters pass data in; 'return' sends a result back.",
                '''
def add(a, b):
    return a + b

def area_of_rectangle(length, width):
    return length * width

print(add(5, 7))
print(area_of_rectangle(4, 6))
''')
        elif choice == "3":
            show_and_run(
                "Default Parameters",
                "A default value is used when no argument is given.",
                '''
def welcome(name, message="Welcome to Python!"):
    print(f"Hi {name}. {message}")

welcome("Ana")
welcome("Ben", "Good luck on your finals!")
''')
        elif choice == "4":
            show_and_run(
                "Functions with Lists",
                "Functions can receive lists and process them.",
                '''
def average(numbers):
    return sum(numbers) / len(numbers)

def get_evens(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return result

data = [1, 2, 3, 4, 5, 6]
print("Average:", average(data))
print("Evens  :", get_evens(data))
''')
        elif choice == "5":
            show_and_run(
                "Recursion",
                "A recursive function calls itself. "
                "Example: factorial (5! = 5 x 4 x 3 x 2 x 1).",
                '''
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

for i in range(1, 7):
    print(f"{i}! = {factorial(i)}")
''')
        else:
            return


# ----------------------------------------------------------------------
# RUN USER-DEFINED PROGRAMS
# ----------------------------------------------------------------------
def run_user_program():
    header("RUN YOUR OWN PYTHON PROGRAM")
    print("Type your Python code below.")
    print("Type  RUN  on a new line to execute it.")
    print("Type  CANCEL  to go back to the main menu.")
    print("(Tip: use 4 spaces or a tab for indentation.)\n")

    while True:
        code_lines = []
        while True:
            text = input(">>> " if not code_lines else "... ")
            if text.strip().upper() == "CANCEL":
                print("Cancelled. Returning to main menu.")
                return
            if text.strip().upper() == "RUN":
                break
            code_lines.append(text)

        code = "\n".join(code_lines)
        if not code.strip():
            print("[!] You did not type any code.")
        else:
            print("\n--- OUTPUT ---")
            try:
                exec(code, {})
            except Exception as error:
                print(f"[!] {type(error).__name__}: {error}")
            print("--------------")

        again = get_choice("\nRun another program? (y/n): ", ["y", "n"])
        if again == "n":
            return
        print("\nType your next program:")


# ----------------------------------------------------------------------
# USER GUIDE
# ----------------------------------------------------------------------
def user_guide():
    header("USER GUIDE")
    print("""
HOW TO USE THIS PROGRAM
1. Type the number of the topic you want, then press Enter.
2. Inside a topic, choose an example to see:
      - an explanation,
      - the code, and
      - the actual output.
3. Choose the 'Back to Main Menu' option to return anytime.
4. Choose 'Run Your Own Program' to type and run your own code:
      - type your code line by line,
      - type RUN to execute, or CANCEL to go back.
5. Choose 'Exit' to close the program.

If you type something invalid, the program will show an error
message and ask you again.
""")
    pause()


# ----------------------------------------------------------------------
# MAIN MENU
# ----------------------------------------------------------------------
def main():
    header("PYTHON FUNDAMENTALS - INTERACTIVE MENU")
    print("Welcome! Learn and experiment with Python basics.".center(60))

    while True:
        print()
        line("-")
        print("MAIN MENU".center(60))
        line("-")
        print("[1] Print Statements")
        print("[2] Variables")
        print("[3] Operators")
        print("[4] Conditionals")
        print("[5] Loops")
        print("[6] Lists")
        print("[7] Functions")
        print("[8] Run Your Own Python Program")
        print("[9] User Guide")
        print("[0] Exit")
        choice = get_choice("Enter your choice (0-9): ",
                            [str(n) for n in range(10)])

        if choice == "1":
            print_menu()
        elif choice == "2":
            variables_menu()
        elif choice == "3":
            operators_menu()
        elif choice == "4":
            conditionals_menu()
        elif choice == "5":
            loops_menu()
        elif choice == "6":
            lists_menu()
        elif choice == "7":
            functions_menu()
        elif choice == "8":
            run_user_program()
        elif choice == "9":
            user_guide()
        else:
            print("\nThank you for using the program. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram closed. Goodbye!")
