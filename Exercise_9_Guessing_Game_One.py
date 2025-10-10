# Exercise 9 - Guessing Game One
# Generate a random number between 1 and 9 (including 1 and 9). Ask the user to guess the number, then tell them whether they guessed too low, too high, or exactly right.
# Extra#1 Keep the game going until the user types “exit”
# Extra#2 Keep track of how many guesses the user has taken, and when the game ends, print this out.

game = "y"
while game == "y":
    import random
    num = random.randint(1,9)
    pick = int(input("Guess the number... "))
    if pick > num:
        print("Too high...")
    elif pick < num:
        print("Too low...")
    else:
        print("You guessed!")
    game = input("Type exit to quit, type y to keep playing: ")
    if game != "y":
        break
