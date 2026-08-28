import random

# List of words
words = [
    "python",
    "computer",
    "programming",
    "hangman",
    "developer",
    "javascript",
    "technology",
    "artificial",
    "intelligence",
    "keyboard",
    "internet",
    "software",
    "hardware",
    "database",
    "algorithm",
    "coding",
    "application",
    "website",
    "network",
    "security"
]

# Randomly select a word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of wrong guesses
wrong_guesses = 0
max_wrong_guesses = 6

print("=" * 40)
print("        WELCOME TO HANGMAN")
print("=" * 40)

# Game loop
while wrong_guesses < max_wrong_guesses:

    # Display the hidden word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Show remaining attempts
    print("Remaining attempts:", max_wrong_guesses - wrong_guesses)

    # Show guessed letters
    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    # Check if player won
    if "_" not in display_word:
        print("\n🎉 CONGRATULATIONS! YOU WON!")
        print("The word was:", word)
        break

    # Get user input
    guess = input("\nEnter one letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only ONE valid letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed this letter.")
        continue

    # Add guessed letter
    guessed_letters.append(guess)

    # Check correct or wrong
    if guess in word:
        print("✓ Correct guess!")
    else:
        wrong_guesses += 1
        print("✗ Wrong guess!")

# Game over
else:
    print("\n" + "=" * 40)
    print("           GAME OVER!")
    print("=" * 40)
    print("The correct word was:", word)