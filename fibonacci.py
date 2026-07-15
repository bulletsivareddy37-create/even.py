n=int(input())
d=input().strip()
expr=""
sum=0
for i in range(n-1,0,-1):
    if d in str(i):
        sum=sum+i
        if(expr==""):
            expr=expr + str(i)
        else:
            expr = expr + "+ " + str(i)
print(f"{expr}={sum}")

