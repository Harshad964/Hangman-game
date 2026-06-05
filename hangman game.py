import random

print("================================")
print("      HANGMAN GAME")
print("================================")

words = [
    "python",
    "computer",
    "student",
    "college",
    "project"
]

chosen_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("\nGuess the word letter by letter.")
print("You have 6 chances.\n")

while wrong_guesses < max_guesses:

    display_word = ""

    for letter in chosen_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\n🎉 Congratulations!")
        print("You guessed the word:", chosen_word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("Wrong Guess!")
        print("Remaining Chances:", max_guesses - wrong_guesses)

        if wrong_guesses == 1:
            print("""
              O
            """)

        elif wrong_guesses == 2:
            print("""
              O
              |
            """)

        elif wrong_guesses == 3:
            print("""
              O
             /|
            """)

        elif wrong_guesses == 4:
            print("""
              O
             /|\\
            """)

        elif wrong_guesses == 5:
            print("""
              O
             /|\\
             /
            """)

        elif wrong_guesses == 6:
            print("""
              O
             /|\\
             / \\
            """)

if wrong_guesses == max_guesses:
    print("\n💀 Game Over!")
    print("The correct word was:", chosen_word)

print("\nThanks for playing Hangman Game!")