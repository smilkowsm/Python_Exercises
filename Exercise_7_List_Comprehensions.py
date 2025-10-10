# Exercise 7 - List Comprehensions
# Write one line of Python that takes this list a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100] and makes a new list that has only the even elements of this list in it.

# The idea of a list comprehension is to make code more compact to accomplish tasks involving lists.

a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
a_even = [i for i in a if i % 2 == 0]
print(a_even)