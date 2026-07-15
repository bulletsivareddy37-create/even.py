a=int(input())
for i in range(1,a+1):
    print(" "*(i-1),end="")
    for j in range(1,a+1):
        if(i==j):
            print(i,end=" ")
        elif(i<j):
            print(j,end=" ")
        else:
            print(" ",end="")
    for j in range(a-1,i-1,-1):
        print(a-i+1,end=" ")

    print()