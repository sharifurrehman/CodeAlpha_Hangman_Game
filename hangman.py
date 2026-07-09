import random


WORDS = [
    "python",
    "developer",
    "computer",
    "programming",
    "keyboard"
]


def display_word(secret_word, guessed_letters):
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    return display


def hangman():

    print("=" * 50)
    print("         Welcome to Hangman Game")
    print("=" * 50)

    secret_word = random.choice(WORDS)

    guessed_letters = []

    attempts = 6

    while attempts > 0:

        print("\nWord:", display_word(secret_word, guessed_letters))
        print("Remaining Attempts:", attempts)

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct Guess!")

        else:
            attempts -= 1
            print("Wrong Guess!")

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations!")
            print("You guessed the word:", secret_word)
            break

    else:
        print("\nGame Over!")
        print("The correct word was:", secret_word)


if __name__ == "__main__":
    hangman()
    