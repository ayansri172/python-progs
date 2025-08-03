import random

#List of possible numbers
word_list = ['python']

#Choose a random word list
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

#Create display with underscore
display = ['_']* word_length

#Set to track letter
guessed_letter=set()

#Number of allowed guess
lives = 6
print ("Welcome to hangman!")

#Game loop
while lives > 0 and '_' in display:
    print("\n"+''.join (display))
    guess = input("Guess a letter").lowest


    if not guess.isalpha()or len(guess)!=1:
        print ("Enter a single alphabet")
        continue
    if guess in guessed_letter:
        print ("You have guessed it")
        continue
    
    guessed_letter.add(guess)

    if guess in chosen_word:
        for i in range(word_length):
            if chosen_word[i] == guess:
                display[i] = guess
        print(f"Good guess! {guess} is in the word.")
    else:
        lives -= 1
        print(f"Wrong guess! {guess} is not in the word.")
        print(f"Lives left: {lives}")

# Game over condition
if '_' not in display:
    print("\nCongratulations! You guessed the word:", chosen_word)
else:
    print("\nYou lost! The word was:", chosen_word)