
import random

words = ["apple", "mango", "tiger", "apple", "grape"]

word = random.choice(words)

guessed = ""
attempts = 6

print("Welcome to Hangman Game!")

while attempts > 0:
    for letter in word:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    print()

    guess = input("Guess a letter: ")

    if guess in word:
        guessed = guessed + guess
        print("Correct guess!")
    else:
        attempts = attempts - 1
        print("Wrong guess!")

    if all(letter in guessed for letter in word):
        print("You Won!")
        break

if attempts == 0:
    print("You Lost!")
    print("The word was:", word)
