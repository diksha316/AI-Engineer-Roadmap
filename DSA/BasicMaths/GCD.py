num1 = int(input("Enter number1"))
num2 = int(input("Enter number2"))
i=1
gcd=1
while i<=min(num1,num2):
    if num1%i==0 and num2%i==0:
        gcd=i
        #print(gcd)
    i=i+1
print(gcd)