def M(a):
    return a%2
n=int(input())
if(M(n))==0:
    print("even")
else:
    print("odd")
def print_even(x,y):
    for i in range(x,y+1):
        if M(i):
            print(i)
a=int(input())
b=int(input())
print_even(a,b)
