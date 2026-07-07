num = int(input("Enter a number"))
n = num
rev = 0
while num > 0:
    digit = num % 10
    num = num // 10
    rev = rev * 10 + digit
if rev == n:
    print(f"The number {n} is a palindrome number.")
else:
    print(f"The number {n} is not a palindrome number.")
