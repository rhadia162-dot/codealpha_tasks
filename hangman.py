import random

# List of 5 predefined words
words = ["python", "computer", "programming", "keyboard", "developer"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
incorrect_guesses = 0
max_guesses = 6

print("================================")
print("        HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time!")
print("You have 6 incorrect guesses.")

while incorrect_guesses < max_guesses:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses, "/", max_guesses)

    # Check if the player has guessed the whole word
    if "_" not in display_word:
        print("\nCongratulations! 🎉")
        print("You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in word:
        print("Correct guess! ✅")
    else:
        incorrect_guesses += 1
        print("Wrong guess! ❌")

else:
    print("\nGame Over! 💀")
    print("The correct word was:", word)

print("\nThanks for playing!")