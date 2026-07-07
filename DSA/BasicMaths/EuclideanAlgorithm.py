num1= int(input("Enter first number:"))
num2= int(input("Enter second number:"))
gcd=1
while num1>0 and num2>0:
    if num1>num2:
        num1=num1%num2
    else:
        num2=num2%num1
    if num1==0:
        gcd=num2
    else:
        gcd=num1
print(gcd)