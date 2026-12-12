# Intermidiate-Task 2 
# HANGMAN GAME  
#---------------

import random
word_list = ["apple", "hangman", "shadow", "gaming", "crocodile", "dinosaur", "guitar", "keyboard", "mountain"]
random_word = random.choice(word_list)
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6


while incorrect_guesses < max_attempts:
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
        continue

    #------- Check the guess --------
    if player_input in  random_word:
        guessed_letters.append(player_input)
        print("The guess was correct")
    else :
        guessed_letters.append(player_input)
        incorrect_guesses +=1 
        print("The guess was wrong")
        print("attempts left = ", max_attempts - incorrect_guesses )

    # ----Win check-----
    all_guessed = True
    for letter in random_word:
        if letter not in guessed_letters:
            all_guessed = False

    if all_guessed:
        print("The word is:", random_word)
        break
# -----After loop win or loss ------
if incorrect_guesses >= max_attempts:
    print("You lost! The word was:", random_word)
else:
    print("Congratulations! You guessed the word!")
