# Python Terminal Wordle

A wordle game built in python and runs in command prompt! 

You have to guess the hidden 5 letter word in six tries or less. ANSI Colour Coded tile feedback, a live QWERTY keyboard, fast search validation across ~15k words and a statistics bar!

![Gameplay Screenshot](image.png)

## What It Does And Why I Made It

I love wordle!! We only get 1 official wordle a day and sometimes I wish we could play infinitely. I tried finding games on my phone but it was just ads or locked behind paywalls. 

So I made this simple python wordle game which doesn't rely that much on external libraries!

## Tech Stack

* **Language:** Made in Python (Only used standard libraries, no external pip dependencies)
* **Built in modules:** `random` for word selection, `os` for cross platform clearing of terminal and windows ANSI initialization. `sys` to resolve bundled asset paths.

## How To Run The Game 

### Option 1: Download executable file (Windows - No python required!)
1. Go to the [**Releases**](https://github.com/Ekansh-coder/python-wordle/releases) page of this repository.
2. Download `python-wordle.exe` under the latest release.
3. Run the file directly or from command prompt to play it! Enjoy!

I challenge everyone to get a three winstreak!

### Option 2: Run from source (Windows, macOS, Linux - needs Python)
1. **Clone the repository**
```sh
git clone https://github.com/Ekansh-coder/python-wordle.git
cd python-wordle
```

2. **Run the game!**
```
python main.py
```

## AI Declaration

AI was used to figure out how to package it into an .exe file, and used in the project for an understanding of how to highlight the letters with colours. No code used in the project was written by AI.