# Exercise 10 - List Overlap Comprehensions
# Take two lists: a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89] b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
# Write a program that returns a list that contains only the elements that are common between the lists (without duplicates). 
# Make sure your program works on two lists of different sizes. Write this using at least one list comprehension.
# Extra#1 - Randomly generate two lists to test this

a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
c = [i for i in a and b if i in a]
print(c)


import random

d = [random.randrange(0,100) for i in range(random.randint(5,15))]
e = [random.randrange(0,100) for i in range(random.randint(5,15))]
f = [i for i in d and e if i in d]
print(d,e)
print(f)