num1= int(input("Enter first number:"))
num2= int(input("Enter second number:"))
i=1
gcd=1
while i<=min(num1,num2):
    if num1%i==0 and num2%i==0:
        gcd=i
    i=i+1
print(gcd)