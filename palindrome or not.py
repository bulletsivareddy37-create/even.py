a=int(input())
tem=a
rev=0
while(a>0):
    d=a%10
    rev=(rev*10)+d
    a=a//10
if(rev==tem):
    print("palindrome number")
else:
    print("not a palindrome")
