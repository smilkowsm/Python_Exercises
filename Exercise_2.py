# Exercise 2 - Odd Or Even
# Ask the user for a number. Depending on whether the number is even or odd, print out an appropriate message to the user.
# If the number is a multiple of 4, print out a different message.
# Ask the user for two numbers: one number to check (call it num) and one number to divide by (check). If check divides evenly into num, tell that to the user. If not, print a different appropriate message

number = int(input("Choose a number: "))
num = int(input("Choose a number for a check: "))
divide = int(input("Choose a number to divide by: "))

if number % 4 == 0:
    print("It's EVEN number and multiplied by 4!")
elif number % 2 == 0:
    print("It's EVEN number")
else:
    print("It's ODD number")

if num % divide == 0:
    print("It divides evenly!")
else:
    print("It doesn't divide evenly!")