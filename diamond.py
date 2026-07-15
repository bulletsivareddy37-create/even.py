a=int(input())
for i in range(1,a+1):
    print(" "*(a-i),end="")
    for j in range(1,i+1):
        print("*",end="")
    for j in range(1,i):
        print("*",end="")
    print()

for i in range(1,a):
    print(" "*(i),end="")
    for j in range(1,a-i+1):
        print("*",end="")
    for j in range(1,a-i):
        print("*",end="")
    print()