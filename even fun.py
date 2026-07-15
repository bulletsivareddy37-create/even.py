def m(a):
    return a%2==0
n=int(input())
if(m(n)):
    print("even")
else:
    print("odd")
def print_odd(c,b):
    sum=0
    c=0
    for i in range(c,b+1):
        if not  m(i):
            sum=sum+i
            c=c+1
    print(sum/c)
x=int(input())
y=int(input())
print_odd(x,y)
