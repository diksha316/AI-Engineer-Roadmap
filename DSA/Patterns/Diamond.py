n=4
for i in range(0,n):
    for j in range(n-1,i,-1):
        print(" ", end="")
    for j in range(2*i+1):
        print("*", end="")
    for j in range(n-1,i,-1):
        print(" ",end="")
    print()
for k in range(1,n):
    for q in range(k):
        print(" ",end="")
    for q in range((2*n)-(2*k)-1):
        print("*",end="")
    for q in range(k):
        print(" ",end="")
    print()
