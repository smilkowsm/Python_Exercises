# Exercise 5 - List Overlap
# Take two lists and write a program that returns a list that contains only the elements that are common between the lists (without duplicates). Make sure your program works on two lists of different sizes.
# a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89] 
# b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13] and write a program that returns a list that contains only the elements that are common between the lists (without duplicates). 
# Extra#1 Randomly generate two lists to test this
# Extra#2 Write this in one line of Python

a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
c = []
for i in a:
    if i in b and i not in c:
        c.append(i)
print(c)
    

import random
d = random.sample(range(0,100),10) # generate random list of integers from range 0 to 100, with 10 elements
e = random.sample(range(0,100),10)
print(d)
print(e)
f = []
for i in d:
    if i in e and i not in f:
        f.append(i)
print(f)