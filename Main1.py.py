import random
words = ["apple", "mango", "tiger", "hello", "chair"]
word = random.choice(words)
guessed = []
attempts = 6
print("Welcome to Hangman Game!")
while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display = display + letter
        else:
            display = display + "_"
    print("Word:", display)
    if "_" not in display:
        print("Congratulations! You won!")
        break
    guess = input("Guess a letter: ").lower()
    if guess in guessed:
        print("You already guessed that letter!")
        continue
    if guess in word:
        print("Correct guess!")
        guessed.append(guess)
    else:
        print("Wrong guess!")
        attempts = attempts - 1
        print("Attempts left:", attempts)
if attempts == 0:
    print("Game Over!")
    print("The word was:", word)
