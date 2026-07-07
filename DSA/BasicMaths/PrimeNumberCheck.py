from math import sqrt
number = int(input("Enter a number:"))
count = 0
i=1
while(i<=sqrt(number)):
    if number%i == 0:
        count=count+1
        if number//i != i:
            count=count+1
    i=i+1
if count == 2:
    print("The number is a prime number")
else:
    print("The number is not a prime number")