from math import sqrt
number = int(input("Enter a number:"))
i=1
while(i<=sqrt(number)):
    if number%i==0:
        print(i)
        if number//i!=i:
            print(number//i)
    i=i+1
