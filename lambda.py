a=int(input())
b=int(input())
ac=0
d=0
sum=0
for i in range(a,b+1):
    fc=0
    for j in range (1,i+1):
        if(i%j==0):
            fc=fc+1
    if(fc==2):
        print(f"sum ",{i})
        ac=ac+1
        if(ac%2==1):
            sum=sum+i
print("sum of all alternative prime numbers=",sum)

