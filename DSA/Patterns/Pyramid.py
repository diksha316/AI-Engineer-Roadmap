n=5
for i in range(0,n):
    for j in range(n-1,i,-1):
        print(" ",end=" ")
    for j in range(0,2*i+1):
        print("*",end=" ")
    for j in range(n-1,i,-1):#Can be removed as thespaces are already printed in the first loop and after printing the stars we are anyways coming out of the loop and going to the next line.
           print(" ",end=" ")
    print()