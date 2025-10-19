import random

def hangman():
    # Predefined list of words
    words = ["apple", "banana", "grape", "orange", "mango"]
    word = random.choice(words)  # Randomly select a word
    guessed = []  # Store guessed letters
    attempts = 6  # Number of wrong guesses allowed

    print("🎮 Welcome to Hangman!")
    print("_ " * len(word))  # Print underscores for the word

    while attempts > 0:
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("❌ Please enter a single alphabet letter.")
            continue

        if guess in guessed:
            print("⚠ You already guessed that letter.")
            continue

        guessed.append(guess)

        if guess in word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")

        # Display current progress
        display_word = ""
        for letter in word:
            if letter in guessed:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word)

        # Check if player won
        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word:", word)
            break
    else:
        print("💀 Game Over! The word was:", word)

# Run the game
hangman()