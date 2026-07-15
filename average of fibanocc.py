n=10
a,b=0,1
sum=0
for i in range (1,n+1):
    sum=sum+a
    c=a+b
    a=b
    b=c
print(sum/n)