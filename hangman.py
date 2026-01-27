import random

# List of predefined words
words = ["python", "computer", "program", "science", "coding"]

# Select a random word
secret_word = random.choice(words)

# Variables
guessed_letters = []
attempts = 6

# Create hidden word
display_word = "_" * len(secret_word)

print("🎯 Welcome to Hangman Game!")
print("Guess the word:", display_word)

# Game loop
while attempts > 0 and "_" in display_word:
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("✅ Correct guess!")
        new_display = ""
        for i in range(len(secret_word)):
            if secret_word[i] in guessed_letters:
                new_display += secret_word[i]
            else:
                new_display += "_"
        display_word = new_display
    else:
        attempts -= 1
        print("❌ Wrong guess! Attempts left:", attempts)

    print("Word:", display_word)

# Result
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("💀 Game Over! The word was:", secret_word)
