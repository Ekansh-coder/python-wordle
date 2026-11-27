import random

def getword():
    with open("words.txt", "r") as file:
        words = [line.strip().lower() for line in file if len(line.strip()) == 5]
        #were only getting the word if it has exactly 5 words after removing the rogue spaces
    return random.choice(words)

def guess():
    while True:
        guess = input("Enter your guess: ").strip().lower()

        if len(guess) != 5:
            print("Invalid guess! The word has to be five letters long!")
        elif not guess.isalpha():
            print("Invalid guess! The word contains only alphabets from A-Z.")
        else:
            return guess

currword = getword()
playerguess = guess()
print("player guess is", playerguess)
print("the word is",currword)