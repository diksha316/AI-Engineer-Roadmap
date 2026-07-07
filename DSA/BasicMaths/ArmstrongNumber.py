num = int(input("Enter a number"))
armstrong_sum = 0
count = 0
n = num
while num > 0:
    digit = num % 10
    count = count + 1
    num = num // 10
new_num = n
while new_num > 0:
    new_digit = new_num % 10
    armstrong_sum = armstrong_sum+( new_digit**count)
    new_num = new_num // 10
print(armstrong_sum)
if armstrong_sum == n:
    print(f"The number {n} is an armstrong number")
else:
    print(f"The number {n} is not an armstrong number")
