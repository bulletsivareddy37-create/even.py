a=int(input())
for i in range(1,a+1):
    for j in range(1,a+1):
        if(j==1 or j==a or i==j or i+j==a+1):
            print("*",end="")
        else:
            print(" ",end="")
    print()