# Exercise 6 - String Lists
# Ask the user for a string and print out whether this string is a palindrome or not. (A palindrome is a string that reads the same forwards and backwards.)

user_string = input("Write something to check: ")
string_list = []
for l in user_string:
    string_list.append(l)
if string_list == string_list[::-1]: # string_list[::-1] - will print from the last element of the list to the first
    print("This is palindrome!")
else:
    print("It's not palindrome...")