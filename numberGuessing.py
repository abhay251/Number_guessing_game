import random
import os

#this function inputs the level of the difficulty and returns the level
def chooseLevel():
    print("The following are the difficulty levels:")
    print("Level 1: Range 1 to 50, 9 lives")
    print("Level 2: Range 1 to 50, 7 lives")
    print("Level 3: Range 1 to 100, 5 lives")
    print("Level 4: Custom range and custom lives!!\n")

    while True:
        difficulty = getValidInt("Enter the level of difficulty", "Enter a valid number between 1 to 4")
        if difficulty<1 or difficulty>4:
            print("Entered number is not a valid difficulty level, please enter again")
        else:
            break

    return difficulty

#this function when called clears the screen
def clear_screen():
    # Check if the operating system is Windows ('nt')
    if os.name == 'nt':
        os.system('cls')
    # For macOS and Linux (posix)
    else:
        os.system('clear')

#this function checks if the input number is higher or lower or equal to the actual number and return -1, 0, 1 accordingly
def numChecker(actualNum, guessedNum):
    if(actualNum == guessedNum):
        return 0
    elif(actualNum< guessedNum):
        return -1
    elif(actualNum> guessedNum):
        return 1

#this function ensures that the value that the user is entering is valid and not invalid
def getValidInt(inpPrompt, errorMsg):
    while True:
        try:
            return int(input(inpPrompt+"\n"))
        except:
            print(errorMsg)


def main():

    while True:
        clear_screen()
        print("""
               Number guessing game!!
              In this game you've to guess a number,
              The computer will tell you wether your guess is higher or lower
              Try to guess the number without running out of lives
              !!GOOD LUCK!! 
              """)
        difficulty = chooseLevel()
        if difficulty == 1:
            min_val = 1
            max_val = 50
            lives = 9
        elif difficulty == 2:
            min_val = 1
            max_val = 50
            lives = 7
        elif difficulty == 3:
            min_val = 1
            max_val = 100
            lives = 5
        elif difficulty == 4:
            min_val = getValidInt("Enter the starting of the range", "That's not a valid number, enter again")
            max_val = getValidInt("Enter the end of the range", "That's not a valid number, enter again")
            if min_val > max_val:
                min_val, max_val = max_val, min_val
            lives = getValidInt("Enter the number of lives you want", "That's not a valid number, enter again")
            if lives <= 0:
                print("You cannot have 0 lives or less than that, so I gave you 1 life ;)")
                lives = 1
        
        actualNumber = random.randint(min_val, max_val)
        won = False

        for turn in range(1,lives+1):
            print(f"\n----------Turn {turn}/{lives}----------")
            print(f'Guess this number between {min_val} and {max_val}')
            guessedNumber = getValidInt("Take your guess!", "That's not a valid number, enter again")
            result = numChecker(actualNumber, guessedNumber)
            if result == 0:
                print("\n!!CONGRATS!! You guessed it correct\n")
                won = True
                break
            elif result == -1:
                print("You guessed it higher than the actual number, try guessing lower.\n")
            elif result == 1:
                print("You guessed it lower than the actual number, try guessing higher.\n")

        if not won:
            print("OOPS!! Looks like you ran out of lives")

        print("\nWould you like to play again?")
        choice = getValidInt("Enter 1 for YES and 0 for NO", "That's not a valid number, enter again")
        if choice == 0:
            break

main()