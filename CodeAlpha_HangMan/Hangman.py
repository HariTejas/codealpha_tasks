import random

words = ["python", "java", "hangman", "coding", "program"]

# Select a random word
word = random.choice(words)
guessed_letters = []
attempts = 6

print("Welcome to Hangman")
print("Guess the word one letter at a time")

# Game loop
while attempts > 0:
    # Display the current word status
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Remaining attempts:", attempts)

    # Check win condition
    if "_" not in display_word:
        print("You guessed the word correctly")
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single valid letter")
        continue

    if guess in guessed_letters:
        print("Letter already guessed")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("Correct guess")
    else:
        print("Wrong guess")
        attempts -= 1

# Game over condition
if attempts == 0:
    print("\nGame Over")
    print("The word was:", word)
