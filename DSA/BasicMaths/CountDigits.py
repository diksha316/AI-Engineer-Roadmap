num = int(input("Enter a number"))
n = num
count = 0
while num > 0:
    digit = num % 10
    count = count + 1
    num = num // 10
print(f"The number of digits in the number {n} are {count}")
