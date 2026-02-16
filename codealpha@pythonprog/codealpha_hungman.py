import random

# Predefined list of words
words = ["apple", "banana", "cherry", "orange", "grapes"]

# Randomly select a word
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("Welcome to Hangman!")
print("Guess the word:", " ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in used_letters:
        print("You already guessed that letter.")
        continue

    used_letters.append(guess)

    if guess in word:
        print("Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print(f"Wrong guess! Attempts left: {attempts}")

    print("Word:", " ".join(guessed))
    print("Used letters:", ", ".join(used_letters))

if "_" not in guessed:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("❌ Out of attempts! The word was:", word)