a=int(input())
for i in range(1,a+1):
    print("  "*(i-1),end="")
    for j in range(1,a-i+2):
        print(j,end=" ")
    for j in range(1,a-i+1):
        print(j,end=" ")
    print()
