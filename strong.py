n=int(input("enter a number"))
temp=n
sum=0
while n>0:
    digit=n%10
    factorial=1
    for i in range(1,digit+1):
        factorial=factorial*i
    sum=sum+factorial
    n=n//10
    
if (temp==sum):
    print(temp,"is Strong number")
else:
    print(temp,"is not Strong number")
