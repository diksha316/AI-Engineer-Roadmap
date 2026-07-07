number = int(input("Enter a number:"))
num = number
reverse = 0
while(number>0):
    digit = number%10
    number = number//10
    reverse = reverse*10 + digit
if(reverse == num):
    print("The number is a palindrome number.")
else:
    print("The number is not a palindrome number.")