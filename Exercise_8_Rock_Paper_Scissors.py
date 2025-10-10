# Exercise 8 - Rock Paper Scissors
# Make a two-player Rock-Paper-Scissors game.
# Ask for player plays (using input), compare them, print out a message of congratulations to the winner, and ask if the players want to start a new game)
# Remember the rules:
# Rock beats scissors
# Scissors beats paper
# Paper beats rock

s = "Yes"

while s == "Yes":

    P1 = input("Player_1 - Rock, Paper, Scissors? ")
    P2 = input("Player_2 - Rock, Paper, Scissors? ")
    if P1 == "Rock" and P2 == "Scissors":
        print("Player_1 is a winner!")
    elif P1 == "Scissors" and P2 == "Paper":
        print("Player_1 is a winner!")
    elif P1 == "Paper" and P2 == "Rock":
        print("Player_1 is a winner!")
    elif P2 == "Rock" and P1 == "Scissors":
        print("Player_2 is a winner!")
    elif P2 == "Scissors" and P1 == "Paper":
        print("Player_2 is a winner!")
    elif P2 == "Paper" and P1 == "Rock":
        print("Player_2 is a winner!")
    else:
        print("Draw!") 
    s = (input("Do you want to play again? Yes/No: "))
    if s == "No":
        break
