n=5
for i in range(0,n):
    val=65
    for j in range(n,i,-1):
        print(chr(val),end=" ")
        val=val+1
    print()