from math import sqrt
number = int(input("Enter a number: "))
i=1
divisor = []
while(i<=sqrt(number)):
    if number%i==0:
        divisor.append(i)
        if number//i!=i:
            divisor.append(number//i)
    i=i+1
divisor.sort()
print(divisor)
for divisor in divisor:
    print(divisor)

