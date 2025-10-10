# Exercise 3 - List Less Than Ten
# Take a list: a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89] and write a program that prints out all the elements of the list that are less than 5.
# Extra#1 Instead of printing the elements one by one, make a new list that has all the elements less than 5 from this list in it and print out this new list.
# Extra#2 Write this in one line of Python.
# Extra#3 Ask the user for a number and return a list that contains only elements from the original list a that are smaller than that number given by the user.

a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = []
for i in a:
    if i < 5:   
        b.append(i) 
print(b)

# Printing 1st till 5th element(excluding 5)
print(a[:4])

c = []
num = int(input("Choose a number: "))
for i in a:
    if i < num:
        c.append(i)
print(c) 