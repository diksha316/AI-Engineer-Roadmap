n=4
for i in range(1,n+1):
    num=1
    right = i
    for j in range(i):
        print(num,end=" ")
        num=num+1
    for j in range((2*n)-(2*i)):
        print(" ",end=" ")
    for j in range(i):
        print(right,end=" ")
        right=right-1
    print()
    

    