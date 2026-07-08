for i in range(0,5):
    num = 1
    if(i%2 == 0):
        num = 1
    else:
        num = 0
    for j in range(i+1):
        print(num, end= "")
        num = 1-num
    print()