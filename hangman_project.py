
import random
import string
import os
import time

# This gives the ascii art of hanging the man
hang = [
    """

    +----+
    |    |
    |
    |
    |
    ========
    """,
    """

    +----+
    |    |
    |    O
    |
    |
    ========
    """,
    """

    +----+
    |    |
    |    O
    |    |
    |
    ========
    """,
    """

    +----+
    |    |
    |    O
    |   /|
    |
    ========
    """,
    """

    +----+
    |    |
    |    O
    |   /|\\
    |
    ========
    """,
    """

    +----+
    |    |
    |    O
    |   /|\\
    |   /
    ========
    """,
    """

    +----+
    |    |
    |    O
    |   /|\\
    |   / \\
    ========
    """
]


def get_random_word(): # from getting the random word
    try:
        file_path = r"C:\Users\hp\OneDrive\Desktop\project\hang_man\words.txt" # getting the random word from a text file
        with open(file_path,"r",encoding= 'utf-8')as f:
            words = f.read().splitlines()
            return random.choice(words)
    except Exception as _:  # using the string module if the file is not opening
        words = list(string.ascii_lowercase)
        word = "".join(random.choices(words, k= 6))
        return word

def display(secret, hange, life, correct, guessed): # for displaying the player stats
    print(f"Word is: {secret}  lifeline: {life}  guessed_words: {guessed}  corrected_words: {correct}")
    print(hang[hange])

def check_guessed_correct(guess, secret, word, guessed):
    state = 0
    for char in guessed: # for check the guess which is already guessed
        if char == guess :
            return secret, -1
    
    secret_list = list(secret)
    for i in range(len(word)): # checking is the guess is correct
        char = word[i]
        if(char == guess):
            secret_list[i] = char
            state = 1

    return "".join(secret_list), state

def refresh():
     # for clearing the terminal again and again
    if(os.name == 'nt'): # for windows
        os.system("cls")
        time.sleep(0.5)
        
    if(os.name == "posix"): # for linux
        os.system("clear")
        time.sleep(0.5)

            

def start():
    word = get_random_word() # the word player wants to guess
    secret_word = "_"*len(word)
    guessed = [] #stores all the guessed char
    correct = [] #stores all the correct char
    lifeline = 6 #number of times a player can guess wrong
    

    while(True):
        display(secret_word, 6-lifeline , lifeline, correct, guessed) #for showing the stats of the player
        if(lifeline == 0): #basecase when user uses his all lives
            print(f"You lose to guess the correct word, The correct word is {word}.")
            break
        
        if(secret_word.count('_') == 0): # checking the number of unguessed char or is the player wins
            print(f"you win the game with {len(guessed) - len(correct)} incorrect guesses")
            break

        guessed_char = input("Please enter your guessed character: ").strip().lower() # taking the guessed char from the player

        if len(guessed_char) != 1 or guessed_char not in string.ascii_lowercase: #ensuring that the players input is correct.
            print("your input is not a char between a-z, try again")
            refresh()
            continue

        secret_word, state  = check_guessed_correct(guessed_char, secret_word, word,guessed) # to check the state of the players according to the guessed char
        
        if(state == 1): # when the player guess the correct char
            correct.append(guessed_char)
            guessed.append(guessed_char)
            print(f"Congrats, you have successful guessed a char which is {guessed_char}")

        if(state == 0): # when the player guess the incorrect char
            lifeline -= 1
            guessed.append(guessed_char)
            print(f"OOPS, Your guess {guessed_char} is wrong. You have loss a life")

        if state == -1 : # when the player guessed the same char again
            print("You have already guessed this letter , try another letter") 
            continue

        refresh()
       


if __name__ == "__main__":

    print("HELLO, WELCOME TO THE HANGMAN GAME")
    
    #Asking the user is they want to play or not 
    while(True):
        acknow =input("for playing enter True and for exist the game enter False: ").lower()     
        if(acknow == "true"):
            print("LETS START THE GAME")
            start() #Here the game starts
            exit(0)
        elif(acknow == "false"):
            exit(0)
        else:
            print("YOU HAVE ENTERED THE WRONG OUTPUT, TRY AGAIN")
    