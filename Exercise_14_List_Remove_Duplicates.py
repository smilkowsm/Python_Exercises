# Exercise 14 - List Remove Duplicates
# Write a program (function!) that takes a list and returns a new list that contains all the elements of the first list minus all the duplicates.
# Extra#1 - Write two different functions to do this - one using a loop and constructing a list, and another using sets.

def lista():
    a = [1,1,2,3,4,4,4,5,6,7,8,8,8]
    b = []
    for i in a:
        if i not in b:
            b.append(i)
    print(b)

lista()

def lista_2():
    a = [1,1,2,3,4,4,4,5,6,7,8,8,8]
    b = set()
    b.update(a)
    print(b)

lista_2()