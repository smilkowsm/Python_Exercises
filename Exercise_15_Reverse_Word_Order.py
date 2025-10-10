# Exercise 15 - Reverse Word Order
# Write a program (using functions) that asks the user for a long string containing multiple words. Print back to the user the same string, except with the words in backwards order.

def reverse_string():
    a = input("Write your string: ")
    b = a.split() # Split string into list with elements - default separator is space
    print(b)
    result = " ".join(b[::-1]) # If list is made of strings, it will join the elements back to string
    print(result)

reverse_string()