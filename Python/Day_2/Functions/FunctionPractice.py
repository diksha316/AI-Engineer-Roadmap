def square(num):
    return num*num
def cube(num):
    return num*num*num
def largest(a,b):
    if a>b:
        return a
    else:
        return b
number = int(input("Enter a number:"))
print("Square of the number is:",square(number))
print("Cube of the number is:",cube(number))
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
print("Larger number is:",largest(a,b))