# Exercise 12 - List Ends
# Write a program that takes a list a = [5, 10, 15, 20, 25] and makes a new list of only the first and last elements of the given list. For practice, write this code inside a function.

a = [5, 10, 15, 20, 25]
b = []

def short_list():
    b.extend([a[0],a[-1]])

short_list()
print(b)