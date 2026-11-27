import random

def getword():
    with open("words.txt", "r") as file:
        words = [line.strip().lower() for line in file if len(line.strip()) == 5]
        #were only getting the word if it has exactly 5 words after removing the rogue spaces
    return random.choice(words)

currword = getword()
print("the word is",currword)