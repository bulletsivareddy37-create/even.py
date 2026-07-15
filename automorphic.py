a=int(input())
b=int(input())
for i in range(a,b+1):
    t=i
    s=i*i
    while True:
        d=s%10
        if(d==t):
            print(i,end=" ")
            break



