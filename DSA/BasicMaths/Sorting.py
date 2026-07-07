from math import sqrt
num = int(input("Enter a number"))
divisor = []
i = 1
while i <= sqrt(num):
    if num % i == 0:
        divisor.append(i)
        if(num//i) != i:
            divisor.append(num//i)
    i+=1
divisor.sort()
for divisor in divisor:
    print(divisor)
