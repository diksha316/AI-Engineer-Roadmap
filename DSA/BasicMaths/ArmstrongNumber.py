number = int(input("Enter a number:"))
num = number
armstrong_sum = 0
count = 0
while(number>0):
    digit = number%10
    count = count+1
    number = number//10
new_num = num
while(new_num>0):
    new_digit = new_num%10
    armstrong_sum = armstrong_sum + (new_digit**count)
    new_num = new_num//10

if(armstrong_sum == num):
    print("The number is an Armstrong Number",armstrong_sum)
else:
    print("The number is not an Armstrong Number",armstrong_sum)