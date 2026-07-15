a=int(input())
for i in range(1,a+1):
    for j in range(1,a-i+1):
        print(" ",end="")
    print("*",end="")
    if(i>1):
        for j in range(1, 2 * i - 2):
            print(" ", end="")
        print("*", end="")
    print()
for i in range(1,a):
    for j in range(1,i):
        print(" ",end="")
    print("*",end="")
    for j in range(a+3-2*i):
        print(" ",end="")
    if(i<a-1):
        print("*",end="")
    print()
