# Simple Chatbot Project
# CodeAlpha Internship Task

def show_menu():
    print("\n===== CHATBOT MENU =====")
    print("Available Commands:")
    print("hello")
    print("how are you")
    print("your name")
    print("time")
    print("date")
    print("python")
    print("course")
    print("internship")
    print("weather")
    print("joke")
    print("motivation")
    print("help")
    print("bye")
    print("=========================\n")


def greet():
    print("Bot: Hello! Nice to meet you.")


def health():
    print("Bot: I am fine. Thank you for asking.")


def bot_name():
    print("Bot: My name is Simple ChatBot.")


def python_info():
    print("Bot: Python is a popular programming language.")


def course_info():
    print("Bot: Coding courses help improve programming skills.")


def internship_info():
    print("Bot: Internships provide practical experience.")


def weather_info():
    print("Bot: I cannot access live weather data right now.")


def joke():
    print("Bot: Why do programmers prefer dark mode?")
    print("Bot: Because light attracts bugs!")


def motivation():
    print("Bot: Success comes from continuous learning.")


def help_info():
    show_menu()


def current_time():
    from datetime import datetime
    now = datetime.now()
    print("Bot: Current Time =", now.strftime("%H:%M:%S"))


def current_date():
    from datetime import datetime
    today = datetime.now()
    print("Bot: Today's Date =", today.strftime("%d-%m-%Y"))


def calculator():
    print("\nCalculator Started")

    try:
        num1 = float(input("Enter first number: "))
        op = input("Enter operation (+,-,*,/): ")
        num2 = float(input("Enter second number: "))

        if op == "+":
            print("Result =", num1 + num2)

        elif op == "-":
            print("Result =", num1 - num2)

        elif op == "*":
            print("Result =", num1 * num2)

        elif op == "/":
            if num2 != 0:
                print("Result =", num1 / num2)
            else:
                print("Cannot divide by zero")

        else:
            print("Invalid operation")

    except:
        print("Invalid Input")


def student_details():
    print("Bot: Student learning Python Programming.")


def favorite_language():
    print("Bot: My favorite language is Python.")


def thank_you():
    print("Bot: You're welcome!")


def unknown():
    print("Bot: Sorry, I don't understand that command.")


print("=================================")
print("      WELCOME TO CHATBOT")
print("=================================")

name = input("Enter your name: ")

print("Bot: Welcome", name)
print("Bot: Type 'help' to see commands.")

while True:

    user = input(f"\n{name}: ").lower()

    if user == "hello":
        greet()

    elif user == "how are you":
        health()

    elif user == "your name":
        bot_name()

    elif user == "python":
        python_info()

    elif user == "course":
        course_info()

    elif user == "internship":
        internship_info()

    elif user == "weather":
        weather_info()

    elif user == "joke":
        joke()

    elif user == "motivation":
        motivation()

    elif user == "help":
        help_info()

    elif user == "time":
        current_time()

    elif user == "date":
        current_date()

    elif user == "calculator":
        calculator()

    elif user == "student":
        student_details()

    elif user == "favorite language":
        favorite_language()

    elif user == "thanks":
        thank_you()

    elif user == "good morning":
        print("Bot: Good Morning!")

    elif user == "good afternoon":
        print("Bot: Good Afternoon!")

    elif user == "good evening":
        print("Bot: Good Evening!")

    elif user == "who created you":
        print("Bot: I was created using Python.")

    elif user == "what can you do":
        print("Bot: I can chat and perform simple tasks.")

    elif user == "education":
        print("Bot: Education is important for success.")

    elif user == "goal":
        print("Bot: Set goals and work consistently.")

    elif user == "success":
        print("Bot: Hard work and dedication lead to success.")

    elif user == "coding":
        print("Bot: Coding improves problem-solving skills.")

    elif user == "technology":
        print("Bot: Technology changes the world.")

    elif user == "ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "machine learning":
        print("Bot: Machine Learning is a branch of AI.")

    elif user == "data science":
        print("Bot: Data Science helps analyze data.")

    elif user == "java":
        print("Bot: Java is an object-oriented language.")

    elif user == "c++":
        print("Bot: C++ is widely used in software development.")

    elif user == "bye":
        print("Bot: Goodbye", name)
        print("Bot: Have a great day!")
        break

    else:
        unknown()