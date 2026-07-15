def m(a):
    if(a%2==0):
        return "even"
    else:
        return "odd"
n= int(input())
print (m(n))
def num(a,b):
    for i in range(a,b+1):
        if m(i):
            print (i)
x=int(input())
y=int(input())
print (num(x,y))