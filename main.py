import random
import os
import sys

os.system("")

#Function to clear the screen
def clearscreen(stats):
    os.system("cls" if os.name == "nt" else "clear")
    print("\n---------PYTHON WORDLE---------\n\n\n")

    winpct = int((stats["wins"] / stats["played"]) * 100) if stats["played"] > 0 else 0
    print(f"Played: {stats['played']} | Wins: {stats['wins']} ({winpct}%) | Streak: {stats['streak']}\n")

    print("Guess the 5 letter word in six tries or less! (type QUIT to give up!)")

#Loading all words from words.txt into a sorted list
def loadwords():
    basedir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    filepath = os.path.join(basedir, "words.txt")
    with open(filepath, "r", encoding="utf-8") as file:
        wordlista = [line.strip().lower() for line in file if len(line.strip()) == 5]
    return sorted(wordlista)

#Binary search to check if the word is in the list of words
def search(target, wordlist):
    low = 0
    high = len(wordlist) - 1

    while low<=high:
        mid = (low+high)//2
        midword = wordlist[mid]

        if midword == target:
            return True
        elif midword < target:
            low = mid + 1
        else:
            high = mid - 1
    return False

#Process the players guess
def guess(pastguesses, validwords):
    while True:
        guess = input("Enter your guess: ").strip().lower()

        if guess == "quit":
            return "quit"
        elif len(guess) != 5:
            print("Invalid guess! The word has to be five letters long!")
        elif not guess.isalpha():
            print("Invalid guess! The word contains only alphabets from A-Z.")
        elif guess in pastguesses:
            print("You have already guessed that word! Try a different one.")
        elif not search(guess, validwords):
            print("Not a valid word from list! Please enter a valid word.")
        else:
            return guess

#Storing the colours 
GREEN = "\033[42;30m"
YELLOW = "\033[43;30m"
GRAY = "\033[100;97m"
RESET = "\033[0m"

#Check the users guess nad process the colours
def checkguess(pguess, word):
    guesscolours = [GRAY] * 5
    hiddenword = list(word)

    for i in range(5): #Checking for greens
        if pguess[i] == word[i]:
            guesscolours[i] = GREEN
            hiddenword[i] = None
    for i in range(5): #Checking for yellows
        if guesscolours[i] == GRAY and pguess[i] in hiddenword:
            guesscolours[i] = YELLOW
            hiddenword[hiddenword.index(pguess[i])] = None

    result = [f"{guesscolours[i]} {pguess[i].upper()} {RESET}" for i in range(5)] 
    return "".join(result), guesscolours

#Print the empty board (the attempts that have not been guessed)
def printboard(board, attempts=6):
    for row in board:
        print(row)

    remainingrows = attempts-len(board)
    emptyrow = "".join(["[ ]" for _ in range(5)])

    for _ in range(remainingrows):
        print(emptyrow)
    print()

COLOURRANK = { #Ranking colours on priority
    None: 0,
    GRAY: 1,
    YELLOW: 2, 
    GREEN: 3
}

EMOJIMAP = {
    GREEN: f"{GREEN} [G] {RESET}",
    YELLOW: f"{YELLOW} [Y] {RESET}",
    GRAY: f"{GRAY} [N] {RESET}" 
}

#Update keyboard with guesses and word
def updatekeyboard(keyboard, pguess, word, guescolours):
    for i in range(5):
        letter = pguess[i].upper()
        newcolor = guescolours[i]
        if COLOURRANK[newcolor] > COLOURRANK[keyboard[letter]]:
            keyboard[letter] = newcolor

#Printing the keyboard
def printkeyboard(keyboard):
    rows = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
    indents = ["", "  ", "    "]

    for rowindex, row in enumerate(rows):
        keys = []
        for letter in row:
            color = keyboard[letter]
            if color:
                keys.append(f"{color} {letter} {RESET}")
            else:
                keys.append(f"[{letter}]")
        print(indents[rowindex] + " ".join(keys))
    print()

def printsharegrid(colorhistory, won, attempts=6):
    score = f"{len(colorhistory)}/{attempts}" if won else f"X/{attempts}"
    print(f"\nScore:\n")
    for row in colorhistory:
        print("".join(EMOJIMAP[color] for color in row))
    print()

#Play one round
def playround(wordlist, stats):
    #Variables
    currword = random.choice(wordlist)
    attempts = 6 
    board= []
    colorhistory = []
    guessedwords = set()
    keyboard = {letter : None for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}

    clearscreen(stats)

    printboard(board, attempts)
    printkeyboard(keyboard)

    for turn in range(1, attempts+1):
        print(f"Guess {turn}/{attempts}")
        playerguess = guess(guessedwords, wordlist)

        if playerguess == "quit":
            break

        guessedwords.add(playerguess)
        
        feedback, guesscolors = checkguess(playerguess, currword)
        board.append(feedback)
        colorhistory.append(guesscolors)
        updatekeyboard(keyboard, playerguess, currword, guesscolors)

        clearscreen(stats)
        printboard(board, attempts)
        printkeyboard(keyboard)

        if playerguess == currword:
            stats["played"] += 1
            stats["wins"] += 1
            stats["streak"] += 1

            clearscreen(stats)
            printboard(board, attempts)
            printkeyboard(keyboard)
            print(f"You won in {turn}/{attempts} tries!")
            printsharegrid(colorhistory, won=True, attempts=attempts)
            return 

    stats["played"]+=1
    stats["streak"]=0

    clearscreen(stats)
    printboard(board, attempts)
    printkeyboard(keyboard)
    
    print(f"Game over! The word was {currword.upper()}")
    printsharegrid(colorhistory, won=False, attempts=attempts)

#Main
def main():

    wordlist = loadwords()
    stats = {
        "played":0,
        "wins": 0,
        "streak":0
    }

    while True:
        playround(wordlist, stats)
        while True:
            choice = input("Play again? (y/n): ").strip().lower()
            if choice in ("y", "yes"):
                break
            elif choice in ("n", "no"):
                print("Thank you for playing!")
                return
            else:
                print("Please enter a valid choice.")


main()
