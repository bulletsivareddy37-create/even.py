a=int(input())
for i in range(1,a+1):
    for j in range(1,i+1):
        if (j==1 or i==j):
            print("*",end="")
        else:
            print(" ",end="")
    for j in range(1,2*(a-i)+1):
        print(" ",end="")
    for j in range(1,i+1):
        if(i+j==a or j==5):
            print("*",end="")
        print(" ",end="")

    print()