# Question 1 - Guess the number

import random   # Import random module

# system will select a random number between 1 and 10
random_number = random.randint(1, 10)

# getting input from the user for the guess
guess = int(input("Enter your guess (1 to 10): "))

# While loop condition for getting the correct number guess
while guess != random_number:

    print("GUESS THE CORRECT NUMBER : Clue -If you add 1 to the correct number you get", random_number + 1)

    # Check if the user provided number is too high
    if guess > random_number:
        print("Your guess is too high")

    # Check if the user provided number is too low
    elif guess < random_number:
        print("Your guess is too low")

    # Take input from user again for next attempt
    guess = int(input("Enter your number again: "))

# When while loop ends, the user guess is correct
print("Correct! You found the number")

# Question 2 - Word Scramble

# Importing random function
import random

# Providing available list if words as variable
Available_words = ['python', 'javascript','java','automation','selenium', 'guvi', 'pytest']

# Selecting random word from the provided list
Random_word = random.choice(Available_words)

# scrambling the selected word
letters = list(Random_word)
random.shuffle(letters)
Scrambled = ''.join(letters)

print("Unscramble this word:", Scrambled)

# While Condition for user to  enter the correct word
while True:
    User_input = input("Enter your guess: ")

    if User_input == Random_word:
        print("Correct! You guessed the word.")
        break
    else:
        print("Wrong! Try again.")

