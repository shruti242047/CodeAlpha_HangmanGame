# 🎮 Hangman Game — CodeAlpha Internship

## 📌 Project Overview

This project is a simple **text-based Hangman Game** developed in Python as part of the **CodeAlpha Python Programming Internship**.

The player has to guess a randomly selected word one letter at a time. The player can make a maximum of **6 incorrect guesses** before the game ends.

## ✨ Features

* Randomly selects a word from 5 predefined words.
* Allows the player to guess one letter at a time.
* Displays correctly guessed letters.
* Tracks previously guessed letters.
* Allows a maximum of 6 incorrect guesses.
* Validates user input.
* Displays whether the player wins or loses.
* Console-based and easy to play.

## 🛠️ Technologies Used

* **Python**
* `random` module
* Lists
* Strings
* `while` loop
* `for` loop
* `if-else` statements
* User input

## 📂 Project Structure

```text
CodeAlpha_HangmanGame/
│
├── hangman.py
├── README.md
└── .gitignore
```

## ⚙️ How to Run

### 1. Install Python

Make sure Python is installed on your computer.

Check the installation using:

```bash
python --version
```

### 2. Clone or download the project

Open the project folder in **VS Code** or another Python editor.

### 3. Run the program

Open the terminal inside the project folder and execute:

```bash
python hangman.py
```

## 🎯 How to Play

1. The computer randomly selects one word.
2. The word is displayed as blank spaces.
3. Enter one letter at a time.
4. If the letter is correct, it is revealed.
5. If the letter is incorrect, one attempt is lost.
6. You have a maximum of **6 wrong guesses**.
7. Reveal all letters before using all attempts to win.

## 🖥️ Sample Output

```text
================================
       HANGMAN GAME
================================
Guess the word one letter at a time!
You have 6 wrong attempts.

Word: _ _ _ _ _ _
Guessed letters:
Remaining attempts: 6
Enter a letter: p

Correct guess!

Word: p _ _ _ _ _
Guessed letters: p
Remaining attempts: 6
```

Example of an incorrect guess:

```text
Enter a letter: z

Wrong guess!
You have 5 attempts left.
```

Winning result:

```text
================================
🎉 Congratulations! You won!
The word was: python
================================
```

Losing result:

```text
================================
❌ Game Over!
The correct word was: python
================================
```

## 🧠 Concepts Learned

Through this project, I practiced:

* Python variables
* Lists and strings
* Random word selection
* Loops and conditional statements
* User input handling
* Input validation
* Tracking game state
* Basic problem-solving and program logic

## 🚀 Future Improvements

Possible future improvements include:

* Adding more words
* Adding different difficulty levels
* Adding a graphical user interface
* Adding a visual Hangman display
* Keeping score between multiple rounds

## 👩‍💻 Author

**Shruti Shirke**

### CodeAlpha Python Programming Internship — Task 1

**Project:** Hangman Game
