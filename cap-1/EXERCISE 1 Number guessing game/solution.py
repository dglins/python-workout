"""
For this exercise:

 Write a function (guessing_game) that takes no arguments.
 When run, the function chooses a random integer between 0 and 100 (inclusive).
 Then ask the user to guess what number has been chosen.
 Each time the user enters a guess, the program indicates one of the following:
    – Too high
    – Too low
    – Just right
 If the user guesses correctly, the program exits. Otherwise, the user is asked to try again.
 The program only exits after the user guesses correctly.
"""
from random import randint

def guessing_game():
    number: int = randint(0, 100)
    input_guess: int = 0
    print("Guess a number between 0 and 100: ")
    while  input_guess != number:
        input_guess: int = int(input(""))
        if input_guess > number:
            print("Too high")
        elif input_guess < number:
            print("Too low")
    print("You guessed correctly")


if __name__ == "__main__":
    guessing_game()