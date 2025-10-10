# Exercise 1 - Character Input
# Create a program that asks the user to enter their name and their age. Print out a message addressed to them that tells them the year that they will turn 100 years old.
# Add on asking the user for another number and printing out that many copies of the previous message.
# Print out that many copies of the previous message on separate lines.
name = input("What's your name? ")
age = int(input("How old are you? "))
age_100 = (100 - age) + 2025
repeat = int(input("Choose a number: "))

while repeat > 0:
  print(f"Hello {name}! You'll turn 100 in {age_100}!\n")
  repeat -= 1
