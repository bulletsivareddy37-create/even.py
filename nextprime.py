n=int(input())
t=n
s=n
while True:
    n=n+1
    fc=0
    for i in range(1,n+1):
        if(n%i==0):
            fc=fc+1
    if(fc==2):
        print(f"After prime number {s} is {i} ")
        break
while True:
    t=(t-1)
    f=0
    for j in range(1,t+1):
        if(t%j==0):
            f=f+1
    if(f==2):
        print(f"Before prime number of {s} is {j} ")
        break
d=i-s
ap=j-s
if(ap>d):
    print(ap-d)
else:
    print(d)
