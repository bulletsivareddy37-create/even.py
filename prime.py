a=int(input())
for i in range(1,a+1):
    n=2
    for j in range(1,i+1):
        while True:
            fc=0
            for k in range(1,n+1):
                if(n%k==0):
                    fc=fc+1
            if(fc==2):
                print(n,end=" ")
                n=n+1
                break
            n=n+1
    print()
