n=10
a,b=0,1
ac=0
for i in range(1,n+1):
    ac=ac+1
    if(ac%2==1):
        print(a)
    c=a+b
    a=b
    b=c
    