num = int(input("Enter a number"))
n = num
rev = 0
while(num>0):
    digit = num%10
    num=num//10
    rev = rev*10+digit
print(f"The reverse of the number {n} is {rev}")