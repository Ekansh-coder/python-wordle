import random
import os

os.system("")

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

GREEN = "\033[42;30m"
YELLOW = "\033[43;30m"
GRAY = "\033[100;97m"
RESET = "\033[0m"

def checkguess(pguess, word):
    #initiall every word has to be gray by default
    result = [f"{GRAY} {letter.upper()} {RESET}" for letter in pguess]
    hiddenword = list(word)

    for i in range(5):
        if pguess[i] == word[i]:
            result[i] = f"{GREEN} {pguess[i].upper()} {RESET}"
            hiddenword[i] = None
    for i in range(5):
        if GREEN not in result[i] and pguess[i] in hiddenword:
            result[i] = f"{YELLOW} {pguess[i].upper()} {RESET}"
            matchedindex = hiddenword.index(pguess[i])
            hiddenword[matchedindex] = None

    return "".join(result)

currword = getword()
print("TEST: THE WORD IS", currword)
playerguess = guess()
feedback = checkguess(playerguess, currword)
print(feedback)