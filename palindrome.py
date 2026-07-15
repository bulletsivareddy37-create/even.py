n=int(input())
j=int(input())
c=0
for i in range (n,j+1):
    num_str = str(i)
    power = len(num_str)
    t=i
    sum=0
    while(t>0):
        d=t%10
        sum=sum+d**power
        t=t//10
    if(sum==i):
        c=c+1
        if(c>1):
            print(end=",")
        print(i,end="")

