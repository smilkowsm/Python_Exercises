# Exercise 13 - Fibonacci 
# Write a program that asks the user how many Fibonnaci numbers to generate and then generates them. 
# Take this opportunity to think about how you can use functions. Make sure to ask the user to enter the number of numbers in the sequence to generate. 
# The Fibonnaci seqence is a sequence of numbers where the next number in the sequence is the sum of the previous two numbers in the sequence. 
# The sequence looks like this: 1, 1, 2, 3, 5, 8, 13, …)

def fib_seq():

    sequence = int(input("How many numbers should be in the Fibonacci sequence? "))
    index = 0
    fib = [1,1]

    if sequence == 1:
        print(fib[0])
    elif sequence == 2:
        print(fib)
    else:
        while index < sequence:
            fib2 = fib[index] + fib[index + 1]
            fib.append(fib2)
            index += 1
        print(fib[:-2])

fib_seq()

