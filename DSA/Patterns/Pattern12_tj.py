n=4
for i in range(0,n):
    for j in range(0,2*n):
        if (j<=i):
            print(j+1,end=" ")
        elif(j>i and (2*n)-j<=i+1):
            print((2*n)-j,end=" ")
        else:
            print(" ",end=" ")
    print()