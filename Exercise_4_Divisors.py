# Exercise 4 - Divisors
# Create a program that asks the user for a number and then prints out a list of all the divisors of that number.(number that divides evenly into another number, like 13 is a divisor of 26 because it has no remainder.)

num = int(input("Choose a number: "))
a = 1
b = []
while a <= num:
    if num % a == 0:
        b.append(a)
    a += 1
print(b)