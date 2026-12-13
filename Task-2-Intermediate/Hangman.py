# Intermediate-Task 2 
# HANGMAN GAME  
#---------------

import random

word_list = ["apple", "hangman", "shadow", "gaming", "crocodile", "dinosaur", "guitar", "keyboard", "mountain"]


word_hints = {  # A dictionary to give hint to the player of the random word 
    "apple": "A fruit",
    "hangman": "The name of this game",
    "shadow": "Made when light is blocked",
    "gaming": "Playing video games",
    "crocodile": "A big reptile",
    "dinosaur": "Lived millions of years ago",
    "guitar": "A musical instrument with strings",
    "keyboard": "You type on it",
    "mountain": "A very high landform"
}

# One drawing for each number of wrong guesses (0 to 6)
hangman_stages = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========="""
]

#The main body of game 
def play_game():  

    random_word = random.choice(word_list)
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("Hint:", word_hints[random_word])

    while incorrect_guesses < max_attempts:
        print(hangman_stages[incorrect_guesses])
        display = ""

        for letter in random_word:
            if letter in guessed_letters:
                display += letter + " "
            else :
                display += "_ " 
        print(display)
        player_input = input("Enter your guessed letter ").strip().lower()

        #----(Checks player input)----------
        if len(player_input) != 1:
            print("Please enter a single letter.")
            continue
        if not player_input.isalpha():
            print("Letters only.")
            continue
        if player_input in guessed_letters:
            print("You already guessed that letter")
            if player_input not in random_word:
                incorrect_guesses += 1
                print("Wrong Guess")
                print("attempts left = ", max_attempts - incorrect_guesses )
            continue

        #------- Check the guess --------
        if player_input in  random_word:
            guessed_letters.append(player_input)
            print("Correct Guess")
        else :
            guessed_letters.append(player_input)
            incorrect_guesses +=1 
            print("Wrong Guess")
            print("attempts left = ", max_attempts - incorrect_guesses )

        # ----check for win or loss conditions-----
        all_guessed = True
        for letter in random_word:
            if letter not in guessed_letters:
                all_guessed = False

        if all_guessed:
            print("The word is:", random_word)
            break
    # -----After loop win or loss ------
    if incorrect_guesses >= max_attempts:
        print(hangman_stages[6])
        print("You lost! The word was:", random_word)
    else:
        print("Congratulations! You guessed the word!")

# This  Reset the game state if chosen
while True: 
    play_game() #this calls the play_game() function 
    again = input("Do you want to play again? (yes/no) ").strip().lower()
    if again not in ("yes", "y"):
        print("Thanks for playing!")
        break
       
