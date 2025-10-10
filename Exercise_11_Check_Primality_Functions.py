# Exercise 11 - Check Primality Functions
# Ask the user for a number and determine whether the number is prime or not(a prime number is a number that has no divisors - divided only by 1 and itself).

def number():
    return int(input("Pick a number: "))

num = number()
list = [i for i in range(1,num + 1)]
#print(list[1:-1])
prime = 0
for numbers in list[1:-1]:
    wynik = num % numbers  
    #print(num, "%", numbers, "=", wynik)
    if wynik == 0:
        prime =+ 1
#print(prime)
if prime > 0:
    print(num, "is not a prime number.")
else:
    print(num, "is a prime number!")