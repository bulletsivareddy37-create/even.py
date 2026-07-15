def P(a):
    fc=0
    for i in range(1,a+1):
        if(a%i==0):
            fc=fc+1
    if(fc==2):
        return "prime"
    else:
        return "not"
n=int(input())
print(P(n))
n=int(input())
ap=n+1
bp=n-1
while(True):
    if(P(ap)):
        break
    ap=ap+1
while(True):
    if(P(bp)):
        break
    bp=bp-1)