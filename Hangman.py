import random

# List of predefined words
words = ["python", "computer", "program", "coding", "developer"]

# Select a random word
word = random.choice(words)

# Create blanks for the selected word
guessed_word = ["_"] * len(word)

# Store letters already guessed by the player
guessed_letters = []

# Game settings
wrong_guesses = 0
max_attempts = 6

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time!")
print("You have 6 wrong attempts.\n")


# Main game loop
while wrong_guesses < max_attempts and "_" in guessed_word:

    # Display current game status
    print("Word:", " ".join(guessed_word))
    print("Guessed letters:", " ".join(guessed_letters))
    print("Remaining attempts:", max_attempts - wrong_guesses)

    # Take input from player
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.\n")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You have already guessed that letter.\n")
        continue

    # Save the new guess
    guessed_letters.append(guess)

    # Check whether the letter is present in the word
    if guess in word:
        print("Correct guess!\n")

        # Reveal the guessed letter
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("You have", max_attempts - wrong_guesses, "attempts left.\n")


# Check final result
if "_" not in guessed_word:
    print("================================")
    print("🎉 Congratulations! You won!")
    print("The word was:", word)
    print("================================")
else:
    print("================================")
    print("❌ Game Over!")
    print("The correct word was:", word)
    print("================================")