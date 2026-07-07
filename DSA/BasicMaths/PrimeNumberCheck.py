from math import sqrt

number = int(input("Enter a number"))
i = 2
count = 0
while i <= sqrt(number):
    if number % i == 0:
        count += 1
        if number // i != i:
            count += 1
    i += 1
if count == 2:
    print("The number is a prime number")
else:
    print("The number is not a prime number")
