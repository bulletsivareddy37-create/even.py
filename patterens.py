a=int(input())
b=int(input())
for i in range(1,a+1):
    for j in range(1,b+1):
        if(j<=i):
            print(1,end=" ")
    print()
