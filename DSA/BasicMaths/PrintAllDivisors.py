# num = int(input("Enter a number"))
# i=1
# while(i<=num):
#     divisor = num%i
#     if(divisor == 0):
#         print(i)
#     i = i+1

from math import sqrt

num = int(input("Enter a number"))
i = 1
while i <= sqrt(num):
    if num % i == 0:
        print(i) #Till here only will print the first divisor that is the lower number
        if (num // i) != i:#This will check that for example 6 should not be printed
            print(num // i) # now let say for example 2 * x = 36 then x = n/i hence we need to print the upper numbers.
    i = i + 1
