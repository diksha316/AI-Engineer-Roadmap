n=6
for i in range(1,n):
    for j in range(i):
        print("*",end="")
    print()
for k in range(1,n-1):
    for q in range(n-k-1):
        print("*",end="")
    print()