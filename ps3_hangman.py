import random

WORDLIST_FILENAME = "words.txt"

def loadWords():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist

def chooseWord(wordlist):
    """
    wordlist (list): list of words (strings)

    Returns a word from wordlist at random
    """
    return random.choice(wordlist)

# end of helper code
# -----------------------------------

# Load the list of words into the variable wordlist
# so that it can be accessed from anywhere in the program
wordlist = loadWords()

def isWordGuessed(secretWord, lettersGuessed):
    for letter in secretWord:
        if letter not in lettersGuessed:
            return False
    return True



def getGuessedWord(secretWord, lettersGuessed):
    ans = ''
    for letter in secretWord:
        if letter not in lettersGuessed:
            ans = ans + '_ '
        else: 
            ans = ans + letter
    return ans

import string

def getAvailableLetters(lettersGuessed):
    allLetters = string.ascii_lowercase

    for letter in lettersGuessed:
        allLetters = allLetters.replace(letter, '')

    return allLetters

def hangman(secretWord):
    print("Welcome to the game Hangman!")
    print("I am thinking of a word that is", len(secretWord), "letters long")
    print("------------")
    lettersGuessed = []
    mistakesMade = 0

    while mistakesMade < 8:
        print("You have ", 8 - mistakesMade, " guesses left.")
        print("Available Letters: ", getAvailableLetters(lettersGuessed))
        
        guess = input("Please guess a letter: ")
        if guess in lettersGuessed:
            print("Oops! You've already guessed that letter: ",getGuessedWord(secretWord, lettersGuessed))
            print("------------")
        elif guess in secretWord:
            lettersGuessed.append(guess)
            print("Good guess: ", getGuessedWord(secretWord, lettersGuessed))
            print("------------")
            if isWordGuessed(secretWord, lettersGuessed):
                print("Congratulations, you won!")
                return
        else:
            mistakesMade += 1
            lettersGuessed.append(guess)
            print("Oops! That letter is not in my word: ",getGuessedWord(secretWord, lettersGuessed))
            print("------------")
            
    print("Sorry you ran out of guesses. The word was ", secretWord, ".")


# When you've completed your hangman function, uncomment these two lines
# and run this file to test! (hint: you might want to pick your own
# secretWord while you're testing)

secretWord = chooseWord(wordlist).lower()
hangman(secretWord)
